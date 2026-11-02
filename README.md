# Repositori Penelitian & Penulisan Skripsi

> **Judul Skripsi**: *Aplikasi Mobile Berbasis Flutter untuk Penjemputan Sampah Berbasis Lokasi dan Gamifikasi dalam Mendukung Circular Economy Smart Farming (Studi Kasus: Komunitas ASA Sumenep)*

Penelitian ini bertujuan mengembangkan aplikasi mobile berbasis Flutter untuk mendukung layanan penjemputan sampah berbasis lokasi pada komunitas ASA Sumenep sebagai bagian dari ekosistem *circular economy* Smart Farming. Aplikasi menyediakan fitur pengajuan penjemputan, penentuan lokasi pengguna, pemantauan status penjemputan, serta gamifikasi (poin, level, dan penghargaan) untuk meningkatkan partisipasi masyarakat. Poin yang dikumpulkan dapat ditukarkan dengan produk hasil Smart Farming (sayuran, telur, produk pertanian), membentuk siklus ekonomi berkelanjutan.

---

## 📁 Struktur Direktori Repositori

```text
.
├── .antigravity/
│   └── rules.md             # Aturan sistem, etika sitasi, dan batasan kerja AI Co-writer
├── AGENTS.md                # Integrasi konfigurasi aturan workspace untuk asisten AI
├── data/
│   ├── raw/                 # Dataset mentah asli (READ-ONLY, tidak boleh diubah langsung)
│   └── processed/           # Dataset hasil preprocessing, cleaning, dan transformasi
├── src/                     # Source code eksperimen, pipeline pemrosesan, atau model ML
├── notebooks/               # Jupyter Notebooks untuk eksplorasi data (EDA) & eksperimen
├── figures/                 # Gambar grafik resolusi tinggi (.png, .svg) dan diagram alir
├── drafts/                  # Berkas draf penulisan skripsi per bab format Markdown
│   ├── 01_pendahuluan.md
│   ├── 02_tinjauan_pustaka.md
│   ├── 03_metodologi.md
│   ├── 04_hasil_dan_pembahasan.md
│   ├── 05_kesimpulan.md
│   └── 06_daftar_pustaka.md
├── references/
│   ├── references.bib       # Basis data sitasi BibTeX (diekspor dari Zotero/Mendeley)
│   ├── notes_literatur.md   # Catatan kajian pustaka & matriks perbandingan penelitian
│   └── apa.csl              # Style sitasi CSL (American Psychological Association 7th ed.)
├── docx_dist/
│   ├── Contoh_Proposal.docx # Contoh berkas proposal acuan
│   ├── Template_Proposal.docx # Template gaya Word resmi
│   ├── template_kampus.docx # Symlink menuju Template_Proposal.docx untuk Pandoc
│   └── output/              # Berkas dokumen .docx hasil kompilasi
├── scripts/
│   └── build_docx.sh        # Skrip otomatisasi kompilasi Pandoc Markdown -> .docx
├── .gitignore               # Aturan pengabaian cache, data besar, dan file temporer
└── README.md                # Dokumentasi alur kerja dan petunjuk penggunaan repositori
```

---

## 🚀 Alur Kerja Penulisan (Workflow)

```mermaid
flowchart LR
    A[Kajian Literatur & Zotero] -->|Ekspor BibTeX| B[(references.bib)]
    C[Eksperimen Data & Model] -->|Simpan Visualisasi| D[figures/]
    B --> E[Tulis Draf Markdown di drafts/]
    D --> E
    E -->|scripts/build_docx.sh| F[Pandoc + Template Word]
    F --> G[docx_dist/output/skripsi_lengkap.docx]
```

### 1. Menulis Draf Bab
- Tulis naskah skripsi secara modular di folder [`drafts/`](file:///home/oktavian/Dokumen/SKRIPSI/drafts):
  - `01_pendahuluan.md`
  - `02_tinjauan_pustaka.md`
  - `03_metodologi.md`
  - `04_hasil_dan_pembahasan.md`
  - `05_kesimpulan.md`
  - `06_daftar_pustaka.md`

### 2. Mengelola Referensi & Sitasi
1. Simpan referensi jurnal/buku di aplikasi manajer referensi seperti **Zotero** atau **Mendeley**.
2. Ekspor ke format BibTeX dan simpan/perbarui file [`references/references.bib`](file:///home/oktavian/Dokumen/SKRIPSI/references/references.bib).
3. Kutip dalam naskah Markdown menggunakan citation key:
   - Sitasi dalam kurung: `[@smith2021]`
   - Sitasi dalam kalimat: `@smith2021 menyatakan bahwa...`
   - Multi-sitasi: `[@smith2021; @doe2023]`
4. Daftar pustaka akan otomatis dibuat pada bab [`drafts/06_daftar_pustaka.md`](file:///home/oktavian/Dokumen/SKRIPSI/drafts/06_daftar_pustaka.md) melalui kontainer `::: {#refs}`.

### 3. Menyisipkan Gambar & Diagram
- Simpan file gambar beresolusi tinggi di folder [`figures/`](file:///home/oktavian/Dokumen/SKRIPSI/figures).
- Dalam Markdown draf, cukup panggil nama gambarnya langsung (karena path telah dipetakan oleh `--resource-path=.:drafts:figures`):
  ```markdown
  ![Diagram Arsitektur Sistem](arsitektur_sistem.png){#fig:arsitektur}
  ```

### 4. Mengompilasi Dokumen Word (.docx)
Jalankan skrip build di terminal:
```bash
./scripts/build_docx.sh
```

Jika ingin menentukan nama file output khusus:
```bash
./scripts/build_docx.sh proposal_seminar.docx
```

File hasil konversi akan berada di [`docx_dist/output/`](file:///home/oktavian/Dokumen/SKRIPSI/docx_dist/output/) dan secara otomatis mewarisi font, spasi, heading, dan margin dari template kampus.

---

## 🤖 Panduan Kolaborasi dengan AI (Antigravity)

Repositori ini telah dilengkapi dengan aturan ketat untuk asisten AI pada [`.antigravity/rules.md`](file:///home/oktavian/Dokumen/SKRIPSI/.antigravity/rules.md) dan [`AGENTS.md`](file:///home/oktavian/Dokumen/SKRIPSI/AGENTS.md):
- **Gaya Bahasa**: Baku, akademik, kalimat pasif, tanpa kata ganti orang pertama ("saya", "kita", "kami").
- **Zero Hallucination Sitasi**: AI tidak akan pernah mengarang referensi. Hanya sumber pada `references/references.bib` yang boleh disitasi.
- **Keamanan Data Mentah**: File di `data/raw/` bersifat *read-only*.
