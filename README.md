# Repositori Proposal & Penulisan Skripsi (LaTeX / PDF)

> **Judul Skripsi**: *Aplikasi Mobile Berbasis Flutter untuk Penjemputan Sampah Berbasis Lokasi dan Gamifikasi dalam Mendukung Circular Economy Smart Farming*

- **Penulis**: Oktavian Eka Ramadhan (`NIM. 2341720117`)
- **Institusi**: Program Studi Teknik Informatika, Jurusan Teknologi Informasi, Politeknik Negeri Malang (`2026`)
- **Pembimbing Utama**: Habibie Ed Dien, S.Kom., M.T. (`NIP. 19920412 201903 1 013`)
- **Mitra / Lokasi Studi Kasus**: Komunitas ASA Sumenep, Kabupaten Sumenep

Penelitian ini bertujuan mengembangkan aplikasi *mobile* berbasis Flutter untuk perangkat Android guna mendukung layanan penjemputan sampah rumah tangga (organik dan anorganik) berbasis lokasi pada Komunitas ASA Sumenep sebagai bagian dari ekosistem *circular economy Smart Farming*. Aplikasi menyediakan fitur pengajuan penjemputan langsung ke rumah (*on-demand doorstep booking*), penentuan titik lokasi berbasis GPS (*Location-Based Services*), pemantauan (*tracking*) status penjemputan secara *real-time*, serta gamifikasi (poin, *level*, dan *badge/reward*) untuk meningkatkan partisipasi masyarakat. Poin yang dikumpulkan dapat ditukarkan melalui katalog aplikasi dengan produk hasil *Smart Farming* (sayuran segar, telur, dan produk pertanian lainnya) tanpa integrasi *financial payment gateway*.

---

## 📁 Struktur Direktori Repositori

```text
.
├── .antigravity/
│   └── rules.md                      # Aturan sistem, etika sitasi, dan panduan LaTeX AI Co-writer
├── AGENTS.md                         # Integrasi konfigurasi aturan workspace untuk asisten AI
├── main.tex                          # Dokumen utama LaTeX (metadata, susunan sampul, bab, & daftar pustaka)
├── preamble.tex                      # Konfigurasi layout Polinema (XeLaTeX, A4, font, margin, APA 7th)
├── frontmatter/
│   ├── cover.tex                     # Halaman Sampul (margin 4-3-3-3 cm + logo Polinema)
│   └── pengesahan.tex                # Halaman Pengesahan (halaman Romawi i)
├── drafts/                           # Berkas draf bab Proposal Skripsi format LaTeX
│   ├── 01_pendahuluan.tex            # BAB I. PENDAHULUAN
│   ├── 02_landasan_teori.tex         # BAB II. LANDASAN TEORI
│   ├── 03_metodologi_pengembangan.tex# BAB III. METODOLOGI PENGEMBANGAN
│   └── 04_jadwal_pengembangan.tex    # BAB IV. JADWAL PENGEMBANGAN
├── figures/
│   └── logo_polinema.png             # Logo resmi Polinema + aset diagram/mockup UI (.png, .pdf)
├── notes/
│   ├── pertanyaan_wawancara_mitra.md # Bank pertanyaan wawancara mitra ASA Sumenep (catatan_pribadi.md diabaikan Git)
│   └── plan_bab2_consensus.md        # Rencana prompt bertahap Consensus AI untuk penyusunan Bab II
├── references/
│   ├── references.bib                # Basis data sitasi BibTeX untuk biblatex-apa / Biber
│   ├── notes_literatur.md            # Catatan kajian pustaka & matriks perbandingan penelitian
│   └── apa.csl                       # Arsip CSL APA 7th
├── data/
│   ├── raw/                          # Data mentah lapangan & kuesioner SUS/UAT (READ-ONLY)
│   └── processed/                    # Data olahan kebutuhan fitur, rekap Black-Box & skor SUS/UAT
├── src/                              # Skrip pendukung analisis/pengujian atau catatan repo aplikasi Flutter
├── notebooks/                        # Notebook pengolahan skor SUS/UAT, uji lokasi GPS, atau grafik evaluasi
├── scripts/
│   └── build_pdf.sh                  # Skrip kompilasi LaTeX (XeLaTeX + Biber) -> output/*.pdf
├── output/                           # Berkas PDF hasil kompilasi (proposal_skripsi.pdf)
├── build/                            # Berkas temporer kompilasi LaTeX (diabaikan oleh git)
├── docx_dist/                        # Arsip template kampus & draf manual awal (.docx/.pdf)
├── .gitignore                        # Aturan pengabaian file build LaTeX, PDF output, & data besar
└── README.md                         # Dokumentasi alur kerja dan petunjuk penggunaan repositori
```

---

## 🚀 Alur Kerja Penulisan LaTeX

```mermaid
flowchart LR
    A[Kajian Literatur & Zotero] -->|Ekspor BibTeX| B[(references/references.bib)]
    C[Diagram & Mockup UI] -->|Simpan Gambar| D[figures/]
    B --> E[Tulis Draf LaTeX di drafts/*.tex]
    D --> E
    E -->|scripts/build_pdf.sh| F[XeLaTeX + Biber]
    F --> G[output/proposal_skripsi.pdf]
```

### 1. Spesifikasi Format (Mengikuti `DRAFT_BAB_I.pdf`)
- **Ukuran Kertas**: A4.
- **Margin**:
  - Halaman Sampul (`frontmatter/cover.tex`): Kiri `4 cm`, Atas/Kanan/Bawah `3 cm`.
  - Halaman Pengesahan, Daftar, Bab I–IV, dan Daftar Pustaka: Atas/Bawah `2,54 cm`, Kiri/Kanan `3,17 cm`.
- **Font & Spasi**: `Times New Roman` 12 pt (dengan *fallback* otomatis ke `Liberation Serif` / `TeX Gyre Termes` pada sistem Linux/Overleaf), spasi `1,5` (`\onehalfspacing`), rata kiri-kanan, lekukan paragraf `1 cm`, tanpa jarak antarparagraf.
- **Penomoran Halaman**: Romawi kecil (`i`, `ii`, `iii`, `iv`) di tengah bawah untuk bagian awal; angka Arab (`1`, `2`, `3`, ...) di tengah bawah untuk BAB I s.d. Daftar Pustaka.

### 2. Menulis Draf Bab & Sitasi
- Tulis bab di `drafts/*.tex` menggunakan `\chapter{JUDUL KAPITAL}`, `\section{Sub-bab}`, `\subsection{Sub-sub-bab}` **tanpa angka manual**.
- Gunakan `\parencite{citekey}` untuk sitasi dalam kurung, `\textcite{citekey}` untuk sitasi dalam kalimat, dan `\parencite{key1,key2}` untuk multi-sitasi (gaya APA 7th dengan `et al.` dan `&`).
- Cetak miring istilah asing dengan `\textit{...}`.

### 3. Mengompilasi Dokumen PDF

#### A. Instalasi Paket LaTeX di CachyOS / Arch Linux
Pasang *engine* `XeLaTeX`, `Biber`, paket `biblatex-apa`, bahasa Indonesia, dan `latexmk`:
```bash
sudo pacman -S texlive-xetex texlive-latexrecommended texlive-latexextra texlive-bibtexextra texlive-langother texlive-fontsrecommended texlive-binextra biber
```

#### B. Menjalankan Build Lokal
```bash
./scripts/build_pdf.sh
```
Hasil bawaan akan tersimpan di [`output/proposal_skripsi.pdf`](file:///home/oktavian/Dokumen/SKRIPSI/output/proposal_skripsi.pdf). Untuk nama file khusus:
```bash
./scripts/build_pdf.sh proposal_seminar.pdf
```

#### C. Kompilasi di Overleaf
Unggah seluruh struktur *root* (`main.tex`, `preamble.tex`, `frontmatter/`, `drafts/`, `figures/`, `references/references.bib`) ke Overleaf, lalu ubah **Compiler** pada *Menu* Overleaf menjadi **`XeLaTeX`**.

---

## 🤖 Panduan Kolaborasi dengan AI (Antigravity)

Repositori ini dilengkapi aturan penulisan akademik pada [`.antigravity/rules.md`](file:///home/oktavian/Dokumen/SKRIPSI/.antigravity/rules.md) dan [`AGENTS.md`](file:///home/oktavian/Dokumen/SKRIPSI/AGENTS.md):
- **Gaya Bahasa**: Baku, akademik, kalimat pasif, tanpa kata ganti orang pertama ("saya", "kita", "kami"), dengan cetak miring (`\textit{...}`) konsisten untuk istilah asing non-serapan.
- **Zero Hallucination Sitasi**: AI tidak pernah mengarang referensi. Hanya sumber pada `references/references.bib` yang boleh disitasi.
- **Keamanan Data Mentah**: File di `data/raw/` bersifat *read-only*.
