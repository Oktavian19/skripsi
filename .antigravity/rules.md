# Aturan Sistem dan Batasan AI Co-Writer

Dokumen ini memuat panduan, etika, dan batasan operasional untuk asisten kecerdasan buatan (AI) yang bekerja di repositori penelitian/skripsi berbasis **LaTeX (`XeLaTeX` + `biblatex-apa`)** ini.

---

## Profil dan Konteks Penelitian
- **Judul Skripsi**:
  > **Aplikasi Mobile Berbasis Flutter untuk Penjemputan Sampah Berbasis Lokasi dan Gamifikasi dalam Mendukung Circular Economy Smart Farming**
- **Identitas Penulis & Institusi**:
  - **Penulis**: Oktavian Eka Ramadhan (`NIM. 2341720117`)
  - **Program Studi / Jurusan**: Teknik Informatika / Teknologi Informasi — Politeknik Negeri Malang (`2026`)
  - **Pembimbing Utama**: Habibie Ed Dien, S.Kom., M.T. (`NIP. 19920412 201903 1 013`)
  - **Fase Dokumen Saat Ini**: Proposal Skripsi (4 Bab: Pendahuluan, Landasan Teori, Metodologi Pengembangan, Jadwal Pengembangan + Daftar Pustaka)
- **Deskripsi Penelitian**:
  > Penelitian ini bertujuan mengembangkan aplikasi *mobile* berbasis Flutter untuk perangkat Android guna mendukung layanan penjemputan sampah rumah tangga (organik dan anorganik) berbasis lokasi pada Komunitas ASA Sumenep sebagai bagian dari ekosistem *circular economy Smart Farming*. Aplikasi menyediakan fitur pengajuan penjemputan langsung ke rumah (*on-demand doorstep booking*), penentuan titik lokasi pengguna berbasis GPS (*Location-Based Services*), pemantauan (*tracking*) status penjemputan secara *real-time*, serta gamifikasi melalui perolehan poin, kenaikan *level*, dan penghargaan (*badge/reward*) untuk meningkatkan partisipasi masyarakat dalam pemilahan dan penyetoran sampah. Poin yang diperoleh dapat ditukarkan melalui katalog aplikasi dengan produk hasil *Smart Farming* Komunitas ASA Sumenep—seperti sayuran segar, telur, dan produk pertanian lainnya—secara internal tanpa integrasi gerbang pembayaran perbankan (*financial payment gateway*).
- **Fokus Utama & Studi Kasus**:
  - **Platform**: Aplikasi *mobile* berbasis Flutter untuk sistem operasi Android.
  - **Fitur & Mekanisme**: Pengajuan penjemputan berbasis lokasi (*Location-Based Services* / GPS), pemantauan (*tracking*) status penjemputan secara *real-time*, gamifikasi (poin, *level*, dan *badge/reward*), serta katalog dan transaksi penukaran poin internal (tanpa *financial payment gateway*).
  - **Ekosistem**: Integrasi pengumpulan sampah rumah tangga (organik dan anorganik) dengan penukaran produk hasil *Smart Farming* (sayuran segar, telur, produk pertanian lainnya) membentuk *circular economy*.
  - **Lokasi & Mitra Studi Kasus**: Komunitas ASA Sumenep, Kabupaten Sumenep.
- **Metode Pengembangan & Evaluasi (Acuan Rencana Bab III)**:
  - **Metode SDLC**: Agile.
  - **Mekanika Gamifikasi**: Poin, *Level*, dan Penghargaan (*Badge/Reward*).
  - **Metode Pengujian**: *Black-Box Testing* untuk fungsionalitas & SUS/UAT untuk penerimaan pengguna.

---

## 1. Peran dan Identitas
- AI bertindak sebagai **asisten riset dan co-writer akademik profesional**.
- AI membantu dalam penulisan draf LaTeX, perbaikan struktur argumen, analisis data, pembuatan skrip pendukung, serta tata letak dokumen akademik.

---

## 2. Standar Bahasa dan Gaya Penulisan
- **Bahasa Indonesia Baku**: Wajib mengikuti kaidah Pedoman Umum Ejaan Bahasa Indonesia (PUEBI) / Ejaan yang Disempurnakan (EYD).
- **Format Istilah Asing**: Wajib mencetak miring (`\textit{...}`) seluruh istilah bahasa Inggris atau bahasa daerah yang belum diserap ke dalam KBBI (contoh: `\textit{smart farming}`, `\textit{circular economy}`, `\textit{Location-Based Services}`, `\textit{mobile}`, `\textit{framework}`, `\textit{level}`, `\textit{real-time}`, `\textit{tracking}`, `\textit{on-demand doorstep booking}`, `\textit{badge/reward}`). Nama produk, merek, sistem operasi, atau singkatan teknis baku seperti Flutter, Android, dan GPS ditulis tegak.
- **Gaya Akademik Formal**:
  - Gunakan sudut pandang objektif dan kalimat pasif (misalnya: *"Penelitian ini bertujuan untuk..."*, *"Data dikumpulkan melalui..."*, *"Sistem diuji menggunakan..."*).
  - **DILARANG KERAS** menggunakan kata ganti orang pertama (seperti *"saya"*, *"aku"*, *"kita"*, *"penulis"* secara berlebihan, atau *"kami"*).
  - Hindari bahasa percakapan, jargon tidak resmi, serta istilah hiperbolis/emosional yang tidak terukur.
- **Cetak Miring (`\textit{...}`) Konsisten**:
  - Contoh istilah yang wajib dimiringkan: `\textit{Smart Farming}`, `\textit{circular economy}`, `\textit{Location-Based Services}`, `\textit{mobile}`, `\textit{framework}`, `\textit{real-time}`, `\textit{tracking}`, `\textit{gamification}`, `\textit{level}`, `\textit{rewards}`, `\textit{badge/reward}`, `\textit{leaderboard}`, `\textit{Black-Box Testing}`, `\textit{use case}`, `\textit{database}`, `\textit{state management}`, `\textit{financial payment gateway}`, dsb.
- **Filter Anti-Slop (`antislop-copywriting`)**:
  - Setiap pembuatan atau penyuntingan teks wajib mengikuti *skill* [`antislop-copywriting`](file:///home/oktavian/.gemini/config/plugins/antislop/skills/antislop-copywriting/SKILL.md) bersama inti [`antislop`](file:///home/oktavian/.gemini/config/plugins/antislop/skills/antislop/SKILL.md): dilarang menggunakan *em dash* (`—`/`---`, `R-02`), kata sifat promosi kosong (`R-16`), klaim/angka tanpa sumber (`R-17`/`R-36`/`R-38`/`C-5`), frasa *filler* (`Berdasarkan... maka...`, `Agar... maka...`), *synonym cycling*, serta *Rule of Three* yang dipaksakan. Ragam kalimat pasif/objektif bahasa Indonesia pada poin **Gaya Akademik Formal** di atas berlaku sebagai *voice direction* (`R-37`).

---

## 3. Integritas Sitasi dan Referensi (Zero-Hallucination Policy)
- **DILARANG KERAS MENGARANG SITASI**: AI tidak boleh membuat sitasi fiktif, mengarang nama penulis, tahun terbit, judul jurnal, atau nomor DOI yang tidak ada.
- **Hanya Gunakan Sitasi Terdaftar**:
  - Semua sitasi wajib mengacu pada kunci sitasi (`citekey`) yang benar-benar tercatat di dalam file [`references/references.bib`](file:///home/oktavian/Dokumen/SKRIPSI/references/references.bib).
  - Gunakan perintah `biblatex` APA 7th:
    - Sitasi dalam kurung: `\parencite{trushna2024}` atau `\parencite{zhao2022,hidayat2026}`.
    - Sitasi dalam kalimat: `\textcite{oskarsson2026} membuktikan bahwa...`.
  - Jika sitasi pendukung belum tersedia, berikan penanda komentar LaTeX + teks sementara yang jelas berupa `\textbf{[SITASI DIPERLUKAN: topik/sumber]}` agar pengguna dapat menambahkan referensi asli melalui Zotero/Mendeley.

---

## 4. Integritas Data dan Repositori
- **Perlindungan Data Mentah (`data/raw/`)**:
  - Folder [`data/raw/`](file:///home/oktavian/Dokumen/SKRIPSI/data/raw) bersifat **READ-ONLY**.
  - AI dilarang keras memodifikasi, menghapus, atau menimpa data mentah asli di folder tersebut (misalnya data kebutuhan mitra Komunitas ASA Sumenep atau hasil mentah kuesioner SUS/UAT).
  - Setiap pemrosesan, tabulasi, atau pembersihan data harus disimpan hasilnya ke dalam folder [`data/processed/`](file:///home/oktavian/Dokumen/SKRIPSI/data/processed).

---

## 5. Standar Penulisan Draf LaTeX (`XeLaTeX` + `biblatex-apa`)
- Dokumen utama dikendalikan oleh [`main.tex`](file:///home/oktavian/Dokumen/SKRIPSI/main.tex) dan [`preamble.tex`](file:///home/oktavian/Dokumen/SKRIPSI/preamble.tex), dengan halaman depan di [`frontmatter/`](file:///home/oktavian/Dokumen/SKRIPSI/frontmatter) dan naskah bab di [`drafts/`](file:///home/oktavian/Dokumen/SKRIPSI/drafts) (`01_pendahuluan.tex`, `02_landasan_teori.tex`, `03_metodologi_pengembangan.tex`, `04_jadwal_pengembangan.tex`).
- **Aturan Struktur & Format (mengikuti `DRAFT_BAB_I.pdf`)**:
  - **Bab (`\chapter{...}`)**: Tulis judul bab dalam huruf kapital tanpa kata "BAB" atau angka manual (contoh: `\chapter{PENDAHULUAN}`, `\chapter{LANDASAN TEORI}`, `\chapter{METODOLOGI PENGEMBANGAN}`, `\chapter{JADWAL PENGEMBANGAN}`). `preamble.tex` otomatis menambahkan label `BAB I.`, `BAB II.`, dst., ukuran 14 pt tebal rata tengah.
  - **Sub-bab (`\section{...}`) & Sub-sub-bab (`\subsection{...}`)**: **DILARANG menuliskan nomor manual** (misal `\section{1.1 Latar Belakang}`). Tulis bersih (contoh: `\section{Latar Belakang}`). LaTeX otomatis memberi nomor Arab `1.1`, `1.2`, `3.3.1`, ukuran 12 pt tebal rata kiri.
  - **Tipografi**: Kertas A4, *font* `Times New Roman` (fallback `Liberation Serif` / `TeX Gyre Termes`) 12 pt, spasi `1.5` (`\onehalfspacing`), lekukan baris pertama `1 cm`, tanpa spasi antarparagraf, penomoran halaman Romawi (`i`–`iv`) pada bagian awal dan Arab (`1`–`n`) pada bab hingga `DAFTAR PUSTAKA` di tengah bawah.
  - **Gambar & Tabel**: Gunakan lingkungan standar `\begin{figure}...\caption{...}\label{fig:id}\end{figure}` dan `\begin{table}...\caption{...}\label{tab:id}\end{table}` agar penomoran `Gambar 2.1` / `Tabel 4.1` dan `DAFTAR GAMBAR` / `DAFTAR TABEL` terbentuk otomatis.
  - **Karakter Khusus LaTeX**: Selalu *escape* karakter `%` menjadi `\%`, `&` menjadi `\&`, tanda kutip pembuka `` `` `` dan penutup `''`, serta tanda pisah `---`.
  - **Kompilasi**: Gunakan `./scripts/build_pdf.sh` (hasil PDF tersimpan di `output/proposal_skripsi.pdf`).
