#!/usr/bin/env python3
"""Melacak lokasi halaman & baris PDF untuk setiap sitasi pada Bab I dan Bab II,
menambahkan highlight + komentar pada berkas PDF di references/pdfs/, serta
menghasilkan notes/verify_blocks.tex dan notes/verifikasi_sitasi.md.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
BIB_PATH = ROOT / "references" / "references.bib"
RAW_DIR = ROOT / "references" / "pdfs" / "raw"
ANNOT_DIR = ROOT / "references" / "pdfs"
STATUS_JSON = ANNOT_DIR / "download_status.json"
VERIFY_TEX = ROOT / "notes" / "verify_blocks.tex"
VERIFY_MD = ROOT / "notes" / "verifikasi_sitasi.md"

CHAPTER_FILES = [
    ("Bab I", ROOT / "drafts" / "01_pendahuluan.tex"),
    ("Bab II", ROOT / "drafts" / "02_landasan_teori.tex"),
    ("Bab III", ROOT / "drafts" / "03_metodologi_pengembangan.tex"),
]

# Kamus perluasan kata kunci Indonesia -> kata/akar kata ilmiah Inggris
BI_TO_EN: dict[str, list[str]] = {
    "sampah": ["waste", "garbage", "trash", "refuse", "msw"],
    "organik": ["organic", "biodegradable", "food"],
    "anorganik": ["inorganic", "plastic", "recycl", "cardboard", "paper", "bottle"],
    "pemilahan": ["sorting", "segregation", "separation", "separate"],
    "memilah": ["sort", "segregat", "separat"],
    "dipilah": ["sorted", "segregated", "separated"],
    "tercampur": ["mixed", "unseparated", "contaminated"],
    "sumber": ["source"],
    "rumah": ["household", "home", "residential", "domestic", "doorstep"],
    "tangga": ["household"],
    "penjemputan": ["pickup", "collection", "doorstep", "kerbside", "curbside"],
    "dijemput": ["pickup", "collected"],
    "langsung": ["doorstep", "direct", "live", "real-time"],
    "jarak": ["distance", "far", "haversine", "nearest", "proximity"],
    "jadwal": ["schedule", "time", "uncertain", "timeliness"],
    "lokasi": ["location", "geolocation", "gps", "gnss", "position", "point"],
    "koordinat": ["coordinate", "latitude", "longitude", "gps"],
    "rute": ["route", "routing", "path"],
    "bahan": ["fuel", "material"],
    "bakar": ["fuel"],
    "emisi": ["emission", "ghg", "greenhouse", "co2", "carbon"],
    "perawatan": ["maintenance"],
    "kapasitas": ["throughput", "capacity"],
    "residu": ["residual", "residue", "frass"],
    "menurunkan": ["reduc", "decreas", "lower", "cut", "drop"],
    "menekan": ["reduc", "lower", "suppress"],
    "meningkatkan": ["improv", "increas", "rais", "enhanc", "boost"],
    "kelembagaan": ["institutional", "institution", "governance"],
    "bank": ["bank"],
    "sukarela": ["voluntary", "charitable", "informal", "sadaqah"],
    "donasi": ["donation", "charity", "sadaqah"],
    "sedekah": ["sadaqah", "charity", "donation"],
    "sosial": ["social", "community"],
    "pertanian": ["agriculture", "farming", "farm", "agricultural"],
    "hidroponik": ["hydroponic", "soilless"],
    "akuaponik": ["aquaponic", "recirculat"],
    "unggas": ["poultry", "chicken"],
    "ayam": ["poultry", "chicken"],
    "ikan": ["fish", "aquaculture", "catfish"],
    "surya": ["solar", "photovoltaic"],
    "listrik": ["power", "electric", "off-grid", "energy"],
    "biokonversi": ["bioconversion", "conversion"],
    "larva": ["larva", "larvae", "bsfl", "maggot"],
    "maggot": ["maggot", "larvae", "hermetia", "bsf"],
    "kasgot": ["frass", "fertilizer", "residue"],
    "pakan": ["feed", "protein"],
    "protein": ["protein"],
    "patogen": ["pathogen"],
    "logam": ["metal", "heavy"],
    "terdesentralisasi": ["decentralized", "small", "low investment", "indonesia"],
    "kompos": ["compost", "composting"],
    "pengomposan": ["composting"],
    "dalam": ["indoor"],
    "ruang": ["indoor"],
    "padat": ["dense", "urban"],
    "bangunan": ["building", "urban"],
    "terbuka": ["open", "outdoor"],
    "galat": ["error", "accuracy"],
    "ketepatan": ["accuracy", "precision"],
    "akurasi": ["accuracy", "precision"],
    "sinyal": ["signal", "network", "connectivity"],
    "lemah": ["weak", "poor", "low"],
    "keterlambatan": ["delay", "latency"],
    "pengemudi": ["driver", "collector"],
    "notifikasi": ["notification", "alert", "fcm", "messaging"],
    "gamifikasi": ["gamification", "gamified"],
    "motivasi": ["motivation", "motivated", "motives"],
    "intrinsik": ["intrinsic"],
    "ekstrinsik": ["extrinsic"],
    "reputasi": ["reputation"],
    "insentif": ["incentive", "reward"],
    "ekonomi": ["economic"],
    "poin": ["point", "points", "coin"],
    "peringkat": ["leaderboard", "rank"],
    "lencana": ["badge"],
    "tantangan": ["challenge", "mission"],
    "voucer": ["voucher"],
    "hadiah": ["reward", "prize"],
    "kebaruan": ["novelty"],
    "retensi": ["retention"],
    "jangka": ["long-term", "persistence", "sustained"],
    "otonomi": ["autonomy"],
    "kompetensi": ["competence"],
    "waktu": ["time", "development"],
    "kode": ["code", "source", "volume"],
    "bingkai": ["frame", "fps", "render"],
    "memori": ["memory", "ram"],
    "energi": ["energy", "battery"],
    "kegunaan": ["usability", "sus", "usefulness"],
    "mudah": ["easy", "ease"],
    "uji": ["test", "testing", "pilot", "evaluation"],
    "terpisah": ["separate", "gap", "lack", "fragmented"],
    "studi": ["study", "studies", "trial", "review"],
    "edukasi": ["education", "information", "knowledge"],
    "fasilitas": ["facility", "facilities", "infrastructure"],
    "baterai": ["battery", "power"],
    "kompilasi": ["compil", "native", "aot"],
    "luring": ["offline"],
    "keberlanjutan": ["sustainability", "sustainable"],
}

STOPWORDS = {
    "yang", "dan", "di", "ke", "dari", "untuk", "pada", "dalam", "dengan", "atau",
    "sebagai", "bahwa", "ini", "itu", "tersebut", "adalah", "oleh", "serta", "juga",
    "secara", "antara", "lebih", "masih", "belum", "dapat", "mampu", "akan", "tidak",
    "agar", "karena", "hingga", "sampai", "sebesar", "sekitar", "melalui", "berbasis",
    "terhadap", "lain", "seperti", "yaitu", "yakni", "bahkan", "namun", "tetapi",
    "meskipun", "sedangkan", "sementara", "selain", "saat", "ketika", "apabila",
}


@dataclass
class PdfLine:
    page: int
    line_num: int
    text: str
    rect: pymupdf.Rect
    in_ref: bool


def parse_bib_meta(bib_path: Path) -> dict[str, dict[str, str]]:
    text = bib_path.read_text(encoding="utf-8")
    meta: dict[str, dict[str, str]] = {}
    for match in re.finditer(r"@\w+\{([^,]+),(.*?)\n\}", text, flags=re.S):
        key = match.group(1).strip()
        body = match.group(2)
        doi_m = re.search(r"doi\s*=\s*\{([^}]+)\}", body, flags=re.I)
        title_m = re.search(r"^\s*title\s*=\s*\{(.*)\},?\s*$", body, flags=re.M | re.I)
        year_m = re.search(r"year\s*=\s*\{([^}]+)\}", body, flags=re.I)
        if title_m:
            raw_t = re.sub(r"\\textit\{([^}]*)\}", r"\1", title_m.group(1))
            clean_t = re.sub(r"[{}]", "", re.sub(r"\s+", " ", raw_t)).strip()
        else:
            clean_t = key
        meta[key] = {
            "doi": doi_m.group(1).strip() if doi_m else "",
            "title": clean_t,
            "year": year_m.group(1).strip() if year_m else "",
        }
    return meta


def clean_latex_text(s: str) -> str:
    s = re.sub(r"\\verifyblock\{[^}]+\}", "", s)
    s = re.sub(r"\\parencite\{[^}]+\}", "", s)
    s = re.sub(r"\\textcite\{([^}]+)\}", r"[\1]", s)
    s = re.sub(r"\\textit\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\textbf\{([^}]*)\}", r"\1", s)
    s = s.replace(r"\%", "%").replace(r"\&", "&").replace("CO$_2$", "CO2")
    s = re.sub(r"\s*&\s*", "; ", s)
    s = re.sub(r"\\[a-zA-Z]+\s*", " ", s)
    s = re.sub(r"[{}]", "", s)
    return re.sub(r"\s+", " ", s).strip().lstrip("; ")


def extract_pdf_lines(pdf_path: Path) -> list[PdfLine]:
    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    lines: list[PdfLine] = []
    in_refs = False

    for p_idx in range(total_pages):
        page = doc[p_idx]
        page_num = p_idx + 1
        page_h = page.rect.height
        blocks = page.get_text("dict", flags=pymupdf.TEXTFLAGS_SEARCH).get("blocks", [])
        line_counter = 0
        for block in blocks:
            if block.get("type") != 0:
                continue
            for ln in block.get("lines", []):
                txt = "".join(sp.get("text", "") for sp in ln.get("spans", [])).strip()
                if not txt:
                    continue
                rect = pymupdf.Rect(ln["bbox"])
                # Abaikan header/footer halaman yang sangat pendek di tepi atas/bawah
                if (rect.y1 < 36 or rect.y0 > page_h - 32) and len(txt) < 40:
                    continue
                line_counter += 1
                if (
                    page_num >= max(2, int(total_pages * 0.45))
                    and re.match(r"^(?:\d+\.?\s*)?(references|bibliography|daftar pustaka)\s*$", txt, re.I)
                ):
                    in_refs = True
                lines.append(PdfLine(page=page_num, line_num=line_counter, text=txt, rect=rect, in_ref=in_refs))
    doc.close()
    return lines


def build_query_profile(raw_latex_sentence: str) -> tuple[set[str], set[str], set[str]]:
    italic_terms = {
        tok.lower()
        for m in re.finditer(r"\\textit\{([^}]+)\}", raw_latex_sentence)
        for tok in re.findall(r"[a-zA-Z0-9-]{3,}", m.group(1))
    }
    plain = clean_latex_text(raw_latex_sentence)

    # Ekstrak angka (ubah desimal koma ke titik agar cocok dengan PDF Inggris)
    nums: set[str] = set()
    for n in re.findall(r"\b\d+(?:[.,]\d+)?\b", plain):
        nums.add(n)
        nums.add(n.replace(",", "."))
        # Hindari angka tahun sitasi yang berdiri sendiri agar tidak mencocokkan daftar pustaka
    nums -= {"2021", "2022", "2023", "2024", "2025", "2026", "2006"}

    en_stems: set[str] = set(italic_terms)
    words = re.findall(r"[a-zA-Z0-9-]{3,}", plain.lower())
    for w in words:
        if w in STOPWORDS:
            continue
        if w in BI_TO_EN:
            en_stems.update(BI_TO_EN[w])
        else:
            # Kata serapan/Inggris yang sering muncul persis atau mirip di PDF
            en_stems.add(w[:6] if len(w) > 6 else w)

    # Normalisasi tanda hubung
    en_stems = {s for s in en_stems if len(s) >= 3}
    return nums, italic_terms, en_stems


def find_best_match(pdf_lines: list[PdfLine], raw_sentence: str) -> dict | None:
    if not pdf_lines:
        return None
    nums, italic_terms, en_stems = build_query_profile(raw_sentence)

    # Kelompokkan per halaman agar jendela baris tidak melintasi batas halaman
    by_page: dict[int, list[PdfLine]] = {}
    for ln in pdf_lines:
        by_page.setdefault(ln.page, []).append(ln)

    best: dict | None = None
    best_score = -1e9

    for page_num, p_lines in by_page.items():
        n_lines = len(p_lines)
        for start in range(n_lines):
            for win in (1, 2, 3):
                end = start + win
                if end > n_lines:
                    continue
                chunk = p_lines[start:end]
                if all(c.in_ref for c in chunk):
                    continue
                raw_join = " ".join(c.text for c in chunk)
                # Gabungkan kata terpotong tanda hubung di akhir baris
                norm_join = re.sub(r"-\s+", "", raw_join).lower()
                if len(norm_join) < 25:
                    continue

                score = 0.0
                matched_nums = {num for num in nums if re.search(rf"(?<!\d){re.escape(num)}(?!\d)", norm_join)}
                matched_it = {t for t in italic_terms if t in norm_join}
                matched_en = {s for s in en_stems if s in norm_join}

                score += 12.0 * len(matched_nums)
                score += 3.5 * len(matched_it)
                score += 2.0 * len(matched_en)

                if any(c.in_ref for c in chunk):
                    score -= 10.0
                # Sedikit preferensi untuk halaman awal/isi dibanding lampiran, serta jendela ringkas
                if page_num == 1 and ("abstract" in norm_join or len(matched_en) >= 3):
                    score += 1.0
                score -= 0.25 * (win - 1)

                if score > best_score:
                    best_score = score
                    clean_quote = re.sub(r"-\s+", "", raw_join)
                    clean_quote = re.sub(r"\s+", " ", clean_quote).strip()
                    best = {
                        "page": page_num,
                        "line_start": chunk[0].line_num,
                        "line_end": chunk[-1].line_num,
                        "quote": clean_quote,
                        "rects": [c.rect for c in chunk],
                        "score": round(score, 2),
                    }

    return best


def split_sentences_with_cites(paragraph_tex: str) -> list[tuple[str, list[str]]]:
    # Hapus komentar %
    body = "\n".join(ln for ln in paragraph_tex.splitlines() if not ln.strip().startswith("%"))
    # Pisah kalimat pada titik akhir kalimat yang diikuti spasi + huruf besar/macro
    parts = re.split(r"(?<!\bet\sal)(?<!\bNo)(?<!\bhal)(?<=[.!?])\s+(?=[A-Z\\])", body.strip())
    results: list[tuple[str, list[str]]] = []
    for sent in parts:
        keys: list[str] = []
        for m in re.finditer(r"\\(?:paren|text)cite\{([^}]+)\}", sent):
            for k in m.group(1).split(","):
                k = k.strip()
                if k and k not in keys:
                    keys.append(k)
        if keys:
            results.append((sent.strip(), keys))
    return results


def parse_chapters() -> list[dict]:
    blocks: list[dict] = []
    for chap_name, path in CHAPTER_FILES:
        lines = path.read_text(encoding="utf-8").splitlines()
        cur_sec = chap_name
        cur_sub = ""
        buf: list[str] = []

        def flush_buf(block_id: str | None = None) -> None:
            nonlocal buf
            text = "\n".join(buf).strip()
            buf = []
            if not block_id or not text:
                return
            sec_label = f"{chap_name} ({cur_sub or cur_sec})"
            if block_id.startswith("bab2_tab"):
                claims = []
                for ln in text.splitlines():
                    if "\\textcite{" in ln:
                        m = re.search(r"\\textcite\{([^}]+)\}", ln)
                        if m:
                            key = m.group(1).strip()
                            claims.append((ln.strip(), [key]))
            else:
                claims = split_sentences_with_cites(text)
            blocks.append(
                {
                    "id": block_id,
                    "chapter": chap_name,
                    "section": sec_label,
                    "claims": claims,
                }
            )

        for ln in lines:
            sec_m = re.match(r"\\section\{(.+)\}", ln.strip())
            sub_m = re.match(r"\\subsection\{(.+)\}", ln.strip())
            if sec_m:
                flush_buf(None)
                cur_sec = clean_latex_text(sec_m.group(1))
                cur_sub = ""
                continue
            if sub_m:
                flush_buf(None)
                cur_sub = clean_latex_text(sub_m.group(1))
                continue

            vb_m = re.search(r"\\verifyblock\{([^}]+)\}", ln)
            buf.append(ln)
            if vb_m:
                flush_buf(vb_m.group(1).strip())
            elif not ln.strip():
                buf = []

    return blocks


def latex_escape(s: str) -> str:
    # Bersihkan karakter kontrol/aneh
    s = s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", ", ")
    s = s.replace("\u2018", "'").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00a0", " ")
    repl = [
        ("\\", r"\textbackslash{}"),
        ("{", r"\{"),
        ("}", r"\}"),
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]
    for a, b in repl:
        s = s.replace(a, b)
    return s


def main() -> int:
    bib_meta = parse_bib_meta(BIB_PATH)
    status = json.loads(STATUS_JSON.read_text(encoding="utf-8")) if STATUS_JSON.exists() else {}

    # Sinkronkan bila user menaruh PDF manual langsung di references/pdfs/<key>.pdf
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for key in bib_meta:
        raw_p = RAW_DIR / f"{key}.pdf"
        drop_p = ANNOT_DIR / f"{key}.pdf"
        if not raw_p.exists() and drop_p.exists():
            head = drop_p.read_bytes()[:64]
            if b"%PDF-" in head:
                raw_p.write_bytes(drop_p.read_bytes())

    pdf_cache: dict[str, list[PdfLine]] = {}
    for key in sorted(bib_meta):
        raw_p = RAW_DIR / f"{key}.pdf"
        if raw_p.exists():
            pdf_cache[key] = extract_pdf_lines(raw_p)

    blocks = parse_chapters()
    annots_by_key: dict[str, list[dict]] = {}
    md_rows: list[dict] = []
    tex_lines: list[str] = [
        "% Berkas otomatis hasil scripts/verify_citations.py (jangan sunting manual)",
    ]

    for blk in blocks:
        items_tex: list[str] = []
        seen_in_block: set[tuple[str, int, int]] = set()
        for raw_sent, keys in blk["claims"]:
            claim_clean = clean_latex_text(raw_sent)
            claim_short = (claim_clean[:140] + "...") if len(claim_clean) > 140 else claim_clean

            for key in keys:
                if key in pdf_cache:
                    m = find_best_match(pdf_cache[key], raw_sent)
                    if m:
                        quote = m["quote"]
                        if len(quote) > 210:
                            quote = quote[:207].rsplit(" ", 1)[0] + "..."
                        sig = (key, m["page"], m["line_start"])
                        if sig not in seen_in_block:
                            seen_in_block.add(sig)
                            pdf_abs = (ANNOT_DIR / f"{key}.pdf").resolve().as_uri() + f"\\#page={m['page']}"
                            loc_str = f"Hal. {m['page']}, Baris {m['line_start']}-{m['line_end']}"
                            items_tex.append(
                                rf"\item \textbf{{\texttt{{{latex_escape(key)}}}}} "
                                rf"(\href{{{pdf_abs}}}{{{latex_escape(key)}.pdf, {loc_str}}}): "
                                rf"``\textit{{{latex_escape(quote)}}}''"
                            )
                        annots_by_key.setdefault(key, []).append(
                            {
                                "page": m["page"],
                                "line_start": m["line_start"],
                                "line_end": m["line_end"],
                                "rects": m["rects"],
                                "section": blk["section"],
                                "claim": claim_short,
                                "quote": quote,
                            }
                        )
                        md_rows.append(
                            {
                                "section": blk["section"],
                                "key": key,
                                "claim": claim_short,
                                "pdf": f"{key}.pdf",
                                "page": str(m["page"]),
                                "lines": f"{m['line_start']}-{m['line_end']}",
                                "quote": quote,
                                "available": True,
                            }
                        )
                else:
                    doi = bib_meta.get(key, {}).get("doi", "")
                    sig = (key, 0, 0)
                    if sig not in seen_in_block:
                        seen_in_block.add(sig)
                        doi_url = f"https://doi.org/{doi}" if doi else ""
                        items_tex.append(
                            rf"\item \textbf{{\texttt{{{latex_escape(key)}}}}}: "
                            rf"PDF belum tersedia otomatis (unduh manual via "
                            rf"\href{{{doi_url}}}{{\texttt{{DOI: {latex_escape(doi)}}}}} "
                            rf"lalu simpan ke \texttt{{references/pdfs/raw/manual\_download/}})."
                        )
                    md_rows.append(
                        {
                            "section": blk["section"],
                            "key": key,
                            "claim": claim_short,
                            "pdf": f"Belum tersedia (DOI: {doi})",
                            "page": "-",
                            "lines": "-",
                            "quote": "Simpan PDF ke references/pdfs/raw/manual_download/ lalu jalankan ulang ./scripts/build_verify_pdf.sh",
                            "available": False,
                        }
                    )

        if items_tex:
            tex_lines.append(
                rf"\expandafter\gdef\csname verify@{blk['id']}\endcsname{{%"
                + "\n"
                + r"  \par\begin{tcolorbox}[breakable,colback=verifybg,colframe=verifyborder,boxrule=0.5pt,"
                + r"arc=2pt,left=6pt,right=6pt,top=4pt,bottom=4pt,before skip=4pt,after skip=8pt]"
                + "\n"
                + r"  {\scriptsize\setstretch{1.15}\noindent\textbf{Verifikasi Sitasi Sumber:}"
                + "\n"
                + r"  \begin{itemize}[leftmargin=1.2em,topsep=2pt,itemsep=1pt,parsep=0pt]"
                + "\n    "
                + "\n    ".join(items_tex)
                + "\n"
                + r"  \end{itemize}}"
                + "\n"
                + r"  \end{tcolorbox}%"
                + "\n}"
            )

    VERIFY_TEX.write_text("\n".join(tex_lines) + "\n", encoding="utf-8")

    # Tulis PDF teranotasi di references/pdfs/<key>.pdf
    annotated_count = 0
    for key in sorted(pdf_cache):
        raw_p = RAW_DIR / f"{key}.pdf"
        out_p = ANNOT_DIR / f"{key}.pdf"
        doc = pymupdf.open(raw_p)
        seen_rects: set[tuple[int, int, int]] = set()
        for ann in annots_by_key.get(key, []):
            page = doc[ann["page"] - 1]
            sig_r = (ann["page"], ann["line_start"], ann["line_end"])
            if sig_r in seen_rects:
                continue
            seen_rects.add(sig_r)
            try:
                hl = page.add_highlight_annot(ann["rects"])
                hl.set_colors(stroke=(1.0, 0.92, 0.35))
                hl.set_info(
                    title="Verifikasi Sitasi Skripsi",
                    content=(
                        f"Bagian Skripsi: {ann['section']}\n"
                        f"Klaim: {ann['claim']}\n"
                        f"Lokasi PDF: Hal. {ann['page']}, Baris {ann['line_start']}-{ann['line_end']}"
                    ),
                )
                hl.update()
            except Exception:
                pass
        doc.save(out_p, garbage=3, deflate=True)
        doc.close()
        annotated_count += 1

    # Susun notes/verifikasi_sitasi.md (bebas em dash)
    available_keys = sorted(pdf_cache.keys())
    missing_keys = sorted(k for k in bib_meta if k not in pdf_cache)
    md_out: list[str] = [
        "# Indeks Verifikasi Sitasi dan Berkas PDF Daftar Pustaka",
        "",
        "Dokumen ini memetakan setiap kutipan pada Bab I dan Bab II ke berkas PDF sumber di `references/pdfs/` beserta nomor halaman, nomor baris, dan kutipan kalimat aslinya. Seluruh berkas PDF jurnal di `references/pdfs/` teranotasi sorotan kuning dan komentar *sticky note* serta diabaikan oleh Git (`.gitignore`).",
        "",
        f"## 1. Status Ketersediaan PDF ({len(available_keys)}/{len(bib_meta)} Tersedia)",
        "",
        f"- **PDF berhasil diunduh dan dianotasi otomatis ({len(available_keys)} artikel):** "
        + ", ".join(f"[{k}.pdf](file://{(ANNOT_DIR / f'{k}.pdf').resolve()})" for k in available_keys),
    ]
    if missing_keys:
        md_out.append(
            f"- **PDF belum tersedia otomatis karena akses tertutup atau proteksi penerbit ({len(missing_keys)} artikel):**"
        )
        md_out.append("")
        md_out.append("| Citekey | Judul Artikel | Tautan DOI Resmi | Keterangan |")
        md_out.append("|---|---|---|---|")
        for k in missing_keys:
            m = bib_meta[k]
            doi = m["doi"]
            reason = status.get(k, {}).get("reason", "Akses terbatas penerbit")
            if len(reason) > 70:
                reason = reason[:67] + "..."
            md_out.append(f"| `{k}` | {m['title']} | https://doi.org/{doi} | {reason} |")
        md_out.extend(
            [
                "",
                "Untuk melengkapi berkas yang masih kurang, unduh PDF artikel melalui tautan DOI di atas (misalnya memakai akses institusi/kampus), simpan PDF (boleh memakai nama asli penerbit maupun `<citekey>.pdf`) ke folder `references/pdfs/raw/manual_download/`, lalu jalankan ulang `./scripts/build_verify_pdf.sh`.",
            ]
        )

    md_out.extend(
        [
            "",
            "## 2. Peta Verifikasi Sitasi per Bagian (Halaman dan Baris PDF)",
            "",
            "| Bagian Skripsi | Citekey | File PDF | Halaman | Baris | Ringkasan Klaim di Skripsi | Kutipan Konteks di PDF Sumber |",
            "|---|---|---|---|---|---|---|",
        ]
    )
    for row in md_rows:
        claim_cell = row["claim"].replace("|", "/")
        quote_cell = row["quote"].replace("|", "/")
        if row["available"]:
            pdf_link = f"[{row['pdf']}](file://{(ANNOT_DIR / row['pdf']).resolve()}#page={row['page']})"
        else:
            pdf_link = row["pdf"]
        md_out.append(
            f"| {row['section']} | `{row['key']}` | {pdf_link} | {row['page']} | {row['lines']} | {claim_cell} | {quote_cell} |"
        )

    VERIFY_MD.write_text("\n".join(md_out) + "\n", encoding="utf-8")
    print(f"Annotated PDFs: {annotated_count} | Mapped claim rows: {len(md_rows)} | Missing PDFs: {len(missing_keys)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
