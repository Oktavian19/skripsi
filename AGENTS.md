# Aturan Agen AI (Antigravity Workspace Rules)

Seluruh interaksi agen AI dalam repositori ini wajib mematuhi aturan penulisan akademik dan batasan operasional yang tercantum dalam [.antigravity/rules.md](file:///home/oktavian/Dokumen/SKRIPSI/.antigravity/rules.md).

## Ringkasan Aturan Inti:
1. **Peran**: Asisten riset dan co-writer akademik formal.
2. **Bahasa**: Bahasa Indonesia baku (EYD/PUEBI), gaya objektif/kalimat pasif, hindari kata ganti orang pertama ("saya", "kita", "kami"), serta cetak miring (`\textit{...}`) istilah asing non-serapan.
3. **Integritas Sitasi (Zero Hallucination)**: Dilarang keras mengarang referensi/sitasi. Hanya gunakan sitasi yang tercatat dalam `references/references.bib` (`\parencite{...}` / `\textcite{...}`). Jika referensi belum ada, gunakan penanda `\textbf{[SITASI DIPERLUKAN: ...]}`.
4. **Data Mentah Read-Only**: Dilarang mengubah file apa pun di `data/raw/`. Simpan seluruh hasil olahan data di `data/processed/`.
5. **Draf LaTeX**: Draf ditulis per bab di `drafts/*.tex` dan dikompilasi menjadi PDF melalui `main.tex` dan skrip [`scripts/build_pdf.sh`](file:///home/oktavian/Dokumen/SKRIPSI/scripts/build_pdf.sh) (`XeLaTeX` + `Biber`).
