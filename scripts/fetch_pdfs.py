#!/usr/bin/env python3
"""Mengunduh PDF Open Access untuk seluruh entri DOI pada references/references.bib.

PDF asli disimpan di references/pdfs/raw/<citekey>.pdf (diabaikan Git).
Jurnal berbayar atau terproteksi anti-bot dilewati secara aman agar pengguna
dapat menambahkan berkas PDF secara manual bila diperlukan.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:
    import pymupdf
except ImportError:  # pragma: no cover
    pymupdf = None

ROOT = Path(__file__).resolve().parent.parent
BIB_PATH = ROOT / "references" / "references.bib"
RAW_DIR = ROOT / "references" / "pdfs" / "raw"
MANUAL_DIR = RAW_DIR / "manual_download"
USER_PDF_DIR = ROOT / "references" / "pdfs"
STATUS_JSON = ROOT / "references" / "pdfs" / "download_status.json"

HEADERS = {
    "User-Agent": "SkripsiReferenceFetcher/1.0 (mailto:oktavianeka4@gmail.com)",
    "Accept": "application/pdf,application/json;q=0.9,*/*;q=0.8",
}


def parse_bib(bib_path: Path) -> list[dict[str, str]]:
    text = bib_path.read_text(encoding="utf-8")
    entries = []
    for match in re.finditer(r"@\w+\{([^,]+),(.*?)\n\}", text, flags=re.S):
        key = match.group(1).strip()
        body = match.group(2)
        doi_m = re.search(r"doi\s*=\s*\{([^}]+)\}", body, flags=re.I)
        title_m = re.search(r"title\s*=\s*\{(.+?)\}(?:,|\s*\n)", body, flags=re.S | re.I)
        author_m = re.search(r"author\s*=\s*\{(.+?)\}(?:,|\s*\n)", body, flags=re.S | re.I)
        year_m = re.search(r"year\s*=\s*\{?(\d{4})\}?", body, flags=re.I)
        doi = doi_m.group(1).strip() if doi_m else ""
        title = re.sub(r"\s+", " ", title_m.group(1)).strip() if title_m else key
        author = re.sub(r"\s+", " ", author_m.group(1)).strip() if author_m else ""
        year = year_m.group(1).strip() if year_m else ""
        entries.append({"key": key, "doi": doi, "title": title, "author": author, "year": year})
    return entries


def fetch_json(url: str) -> dict | None:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=12) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except Exception:
        return None


def collect_candidate_urls(doi: str) -> list[str]:
    urls: list[str] = []
    seen: set[str] = set()

    def add(u: str | None) -> None:
        if u and u.startswith("http") and u not in seen:
            seen.add(u)
            urls.append(u)

    # 1. Unpaywall API
    up = fetch_json(f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?email=oktavianeka4@gmail.com")
    if up:
        best = up.get("best_oa_location") or {}
        add(best.get("url_for_pdf"))
        for loc in up.get("oa_locations") or []:
            add(loc.get("url_for_pdf"))
        if best.get("pmcid"):
            pmcid = str(best["pmcid"]).strip()
            if not pmcid.upper().startswith("PMC"):
                pmcid = f"PMC{pmcid}"
            add(f"https://europepmc.org/backend/ptpmcrender.fcgi?accid={pmcid}&blobtype=pdf")

    # 2. OpenAlex API
    oa = fetch_json(f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi)}")
    if oa:
        pmcid = (oa.get("ids") or {}).get("pmcid")
        if pmcid:
            pmcid_id = str(pmcid).rstrip("/").split("/")[-1]
            if not pmcid_id.upper().startswith("PMC"):
                pmcid_id = f"PMC{pmcid_id}"
            add(f"https://europepmc.org/backend/ptpmcrender.fcgi?accid={pmcid_id}&blobtype=pdf")
        best = oa.get("best_oa_location") or {}
        add(best.get("pdf_url"))
        for loc in oa.get("locations") or []:
            add(loc.get("pdf_url"))
        if doi.startswith("10.1371/journal.pone."):
            add(f"https://journals.plos.org/plosone/article/file?id={doi}&type=printable")

    # 3. EuropePMC search by DOI (untuk jurnal seperti JMIR / Heliyon yang terindeks PMC)
    epmc = fetch_json(
        f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22{urllib.parse.quote(doi)}%22&format=json"
    )
    if epmc:
        for res in (epmc.get("resultList") or {}).get("result") or []:
            pmcid = res.get("pmcid")
            if pmcid:
                if not str(pmcid).upper().startswith("PMC"):
                    pmcid = f"PMC{pmcid}"
                add(f"https://europepmc.org/backend/ptpmcrender.fcgi?accid={pmcid}&blobtype=pdf")

    # 3. Crossref link metadata
    cr = fetch_json(f"https://api.crossref.org/works/{urllib.parse.quote(doi)}")
    if cr and "message" in cr:
        for link in cr["message"].get("link") or []:
            if "pdf" in (link.get("content-type") or "").lower():
                add(link.get("URL"))

    return urls


def is_valid_pdf(path: Path) -> bool:
    if not path.exists() or path.stat().st_size < 4096:
        return False
    with path.open("rb") as f:
        head = f.read(1024)
    return b"%PDF-" in head[:64]


def try_download_pdf(url: str, dest: Path) -> tuple[bool, str]:
    try:
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) SkripsiReferenceFetcher/1.0",
                "Accept": "application/pdf,*/*;q=0.8",
            },
        )
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = resp.read()
        if b"%PDF-" not in data[:128]:
            return False, "bukan berkas PDF (HTML/laman penerbit)"
        dest.write_bytes(data)
        return True, f"OK ({len(data) // 1024} KB)"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:
        return False, str(e)


def _norm_words(text: str) -> list[str]:
    clean = re.sub(r"[{}\\]", "", text).lower()
    return [w for w in re.findall(r"[a-z0-9]+", clean) if len(w) >= 3]


def _extract_pdf_head(pdf_path: Path) -> str:
    if pymupdf is None:
        return ""
    try:
        doc = pymupdf.open(pdf_path)
        pages = [doc[i].get_text("text") for i in range(min(2, len(doc)))]
        doc.close()
        return "\n".join(pages)
    except Exception:
        return ""


def _match_entry_for_pdf(pdf_path: Path, entries: list[dict[str, str]]) -> tuple[str | None, str]:
    """Mencocokkan PDF unduhan manual ke entri references.bib via citekey, DOI, atau judul+penulis."""
    stem_low = pdf_path.stem.lower()
    for e in entries:
        if stem_low == e["key"].lower():
            return e["key"], "nama citekey"

    head_text = _extract_pdf_head(pdf_path)
    haystack = (pdf_path.name + "\n" + head_text).lower()
    haystack_compact = re.sub(r"\s+", "", haystack)

    # 1. Pencocokan DOI penuh atau akhiran DOI spesifik
    for e in entries:
        doi = e["doi"].lower().strip()
        if not doi:
            continue
        if doi in haystack_compact:
            return e["key"], f"DOI {e['doi']}"
        doi_tail = doi.split("/", 1)[-1]
        if len(doi_tail) >= 6 and doi_tail in haystack_compact:
            return e["key"], f"akhiran DOI {doi_tail}"
        last_seg = doi_tail.split(".")[-1]
        if len(last_seg) >= 5 and any(ch.isdigit() for ch in last_seg) and last_seg in haystack_compact:
            return e["key"], f"ID artikel {last_seg}"

    # 2. Pencocokan kemiripan judul dan nama penulis
    hay_words = set(_norm_words(pdf_path.name.replace("+", " ").replace("_", " ") + " " + head_text))
    stopwords = {"the", "and", "for", "with", "from", "using", "based", "into", "study", "analysis", "system"}
    best_key: str | None = None
    best_score = 0.0
    second_score = 0.0

    for e in entries:
        title_words = [w for w in _norm_words(e["title"]) if w not in stopwords]
        if not title_words:
            continue
        title_hits = sum(1 for w in title_words if w in hay_words)
        title_ratio = title_hits / len(title_words)
        author_tokens = [w for w in _norm_words(e["author"].split(" and ")[0]) if len(w) >= 4]
        author_hits = sum(1 for w in author_tokens if w in hay_words)

        score = title_ratio * 10.0 + (2.0 if author_hits > 0 else 0.0) + (1.0 if e["year"] and e["year"] in hay_words else 0.0)
        if score > best_score:
            second_score = best_score
            best_score = score
            best_key = e["key"]
        elif score > second_score:
            second_score = score

    if best_key and best_score >= 7.5 and (best_score - second_score) >= 1.5:
        return best_key, f"judul & penulis (skor {best_score:.1f})"
    return None, ""


def sync_manual_downloads(entries: list[dict[str, str]], prev_status: dict[str, dict[str, str]]) -> dict[str, str]:
    """Memindahkan PDF valid dari references/pdfs/raw/manual_download/ ke references/pdfs/raw/<citekey>.pdf."""
    imported_sources: dict[str, str] = {}
    if not MANUAL_DIR.exists():
        return imported_sources

    for pdf_path in sorted(MANUAL_DIR.iterdir()):
        if not pdf_path.is_file() or pdf_path.suffix.lower() != ".pdf":
            continue
        if not is_valid_pdf(pdf_path):
            print(f"[MANUAL] INVALID   | {pdf_path.name}")
            continue

        matched_key, reason = _match_entry_for_pdf(pdf_path, entries)
        if not matched_key:
            print(f"[MANUAL] UNMATCHED | {pdf_path.name} (tidak cocok otomatis ke entri bib)")
            continue

        raw_dest = RAW_DIR / f"{matched_key}.pdf"
        if is_valid_pdf(raw_dest):
            print(f"[MANUAL] EXISTS    | {pdf_path.name} -> {matched_key}.pdf (sudah ada di raw/, dibiarkan)")
            continue

        shutil.move(str(pdf_path), str(raw_dest))
        imported_sources[matched_key] = f"manual_download/{pdf_path.name}"
        if matched_key in prev_status:
            prev_status[matched_key]["source"] = imported_sources[matched_key]
        print(f"[MANUAL] IMPORTED  | {pdf_path.name} -> raw/{matched_key}.pdf ({reason})")

    return imported_sources


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Unduh & sinkronkan PDF referensi ke references/pdfs/raw/.")
    parser.add_argument(
        "--local-only",
        action="store_true",
        help="Hanya sinkronkan berkas lokal (manual_download/ & cache) tanpa kueri jaringan.",
    )
    args = parser.parse_args(argv)

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    MANUAL_DIR.mkdir(parents=True, exist_ok=True)
    prev_status: dict[str, dict[str, str]] = {}
    if STATUS_JSON.exists():
        try:
            prev_status = json.loads(STATUS_JSON.read_text(encoding="utf-8"))
        except Exception:
            prev_status = {}

    entries = parse_bib(BIB_PATH)
    imported_sources = sync_manual_downloads(entries, prev_status)
    results: dict[str, dict[str, str]] = {}

    for idx, entry in enumerate(entries, start=1):
        key = entry["key"]
        doi = entry["doi"]
        raw_dest = RAW_DIR / f"{key}.pdf"
        user_drop = USER_PDF_DIR / f"{key}.pdf"

        # Jika pengguna menaruh PDF manual langsung di references/pdfs/<key>.pdf tanpa raw/
        if not is_valid_pdf(raw_dest) and is_valid_pdf(user_drop):
            raw_dest.write_bytes(user_drop.read_bytes())

        if is_valid_pdf(raw_dest):
            prev_entry = prev_status.get(key, {})
            src = imported_sources.get(key) or prev_entry.get("source") or "cache/manual"
            print(f"[{idx:02d}/{len(entries)}] CACHED  | {key}")
            results[key] = {
                "status": "downloaded",
                "doi": doi,
                "source": src,
                "raw_path": str(raw_dest.relative_to(ROOT)),
            }
            continue

        if args.local_only:
            prev_entry = prev_status.get(key, {})
            reason = prev_entry.get("reason", "Menunggu berkas PDF manual di manual_download/")
            print(f"[{idx:02d}/{len(entries)}] MANUAL  | {key:18s} | dilewati (--local-only)")
            results[key] = {
                "status": "manual_needed",
                "doi": doi,
                "reason": reason,
                "doi_url": f"https://doi.org/{doi}" if doi else "",
            }
            continue

        if not doi:
            print(f"[{idx:02d}/{len(entries)}] NO_DOI  | {key}")
            results[key] = {"status": "manual_needed", "doi": "", "reason": "Tidak ada DOI"}
            continue

        candidates = collect_candidate_urls(doi)
        downloaded = False
        last_reason = "Tidak ada tautan PDF Open Access"
        for cand in candidates:
            ok, msg = try_download_pdf(cand, raw_dest)
            if ok:
                print(f"[{idx:02d}/{len(entries)}] OK      | {key:18s} | {msg}")
                results[key] = {
                    "status": "downloaded",
                    "doi": doi,
                    "source": cand,
                    "raw_path": str(raw_dest.relative_to(ROOT)),
                }
                downloaded = True
                break
            last_reason = f"{cand} -> {msg}"

        if not downloaded:
            print(f"[{idx:02d}/{len(entries)}] MANUAL  | {key:18s} | {last_reason[:90]}")
            results[key] = {
                "status": "manual_needed",
                "doi": doi,
                "reason": last_reason,
                "doi_url": f"https://doi.org/{doi}",
            }

    STATUS_JSON.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    ok_n = sum(1 for v in results.values() if v["status"] == "downloaded")
    print(f"\nSelesai: {ok_n}/{len(entries)} PDF tersedia di {RAW_DIR.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
