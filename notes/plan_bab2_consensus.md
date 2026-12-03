# Rencana Penyusunan Bab II Menggunakan Consensus AI

Dokumen ini menjadi panduan kerja bertahap untuk mengumpulkan literatur terverifikasi via **Consensus AI** dan menyusun seluruh sub-bab di [`drafts/02_landasan_teori.tex`](file:///home/oktavian/Dokumen/SKRIPSI/drafts/02_landasan_teori.tex).

## 1. Aturan dan Kriteria Referensi
- **Rentang Tahun:** Wajib mengutamakan jurnal dan prosiding 5 tahun terakhir (**2021-2026**) untuk seluruh sub-bab dan matriks *State of the Art*.
- **Pengecualian Terkontrol:** Teori dasar klasik (misalnya definisi awal gamifikasi atau kerangka kerja konseptual seperti MDA/*Octalysis*) serta dokumentasi teknis resmi untuk **Flutter dan Android** (Sub-bab 2.5) boleh melengkapi sumber jurnal 2021-2026.
- **Bahasa Prompt & Standar Verifikasi:** Seluruh *prompt* Consensus AI ditulis dalam bahasa Inggris agar cakupan jurnal internasional lebih luas, dan setiap hasil wajib menyertakan metadata lengkap (**Penulis, Tahun, Judul, Nama Jurnal/Konferensi, Volume, Nomor, Halaman, dan DOI/URL resmi**).
- **Zero Hallucination:** Setiap rujukan yang dikirim kembali akan dicek kelengkapan metadata/DOI-nya, didaftarkan ke `references/references.bib` dan `references/notes_literatur.md`, baru kemudian ditulis ke dalam `drafts/02_landasan_teori.tex`.

## 2. Inventaris Referensi yang Sudah Ada di `references/references.bib`
Tujuh artikel berikut sudah terverifikasi via DOI dari penyusunan Bab I dan dapat langsung dipakai ulang untuk memperkuat **Sub-bab 2.1** dan **Sub-bab 2.4** (tidak perlu dicari ulang di Consensus AI):
1. `trushna2024` (Trushna et al., 2024): *Systematic review* intervensi pemilahan sampah rumah tangga.
2. `zhang2023` (Zhang et al., 2023): Hambatan pemilahan sampah wajib untuk *circular economy* (jarak dan jadwal).
3. `oskarsson2026` (Óskarsson et al., 2026): Efektivitas infrastruktur *doorstep collection* menurunkan residu 37% dan organik 54%.
4. `moeini2024` (Moeini et al., 2024): Ketiadaan *doorstep collection* dan kurangnya pemanfaatan teknologi sebagai penghambat utama.
5. `hidayat2026` (Hidayat & Habibah, 2026): *Community-based circular economy* pada bank sampah di Indonesia (Ciamis).
6. `zhao2022` (Zhao et al., 2022): Efektivitas insentif ekstrinsik berupa poin tukar barang lokal pada pemilahan sampah.
7. `han2023` (Han et al., 2023): Sinergi komplementer antara insentif ekonomi dan insentif reputasi dalam pemilahan sampah.

## 3. Alur Kerja Bertahap (User <-> Agen)
Setiap kali satu langkah di bawah ini dijalankan pada Consensus AI, kirimkan salinan respons lengkapnya (beserta daftar sumber dan DOI) ke obrolan agar agen memverifikasi sitasi, memperbarui `references/references.bib` + `references/notes_literatur.md`, dan menulis sub-bab terkait di `drafts/02_landasan_teori.tex`.

- [x] **Langkah 1 (Batch Prompt 1):** Sub-bab 2.1 tambahan (*On-demand doorstep waste pickup*, bank sampah digital, dan *sedekah sampah* / partisipasi sukarela)
- [x] **Langkah 2 (Batch Prompt 2):** Sub-bab 2.2 (*Circular Smart Farming* & biokonversi sampah organik menggunakan *Black Soldier Fly* / maggot ke pakan ternak dan pertanian)
- [x] **Langkah 3 (Batch Prompt 3):** Sub-bab 2.3 (*Location-Based Services*, GPS *geofencing/geolocation*, dan *real-time driver/vehicle tracking* pada aplikasi *mobile*)
- [x] **Langkah 4 (Batch Prompt 4):** Sub-bab 2.4 (Teori & kerangka gamifikasi, poin/level/badge, dan motivasi intrinsik-ekstrinsik pada aplikasi pro-lingkungan/pengelolaan sampah)
- [x] **Langkah 5 (Batch Prompt 5):** Sub-bab 2.5 (Kajian ilmiah *framework* Flutter, performa aplikasi *mobile* Android, dan pustaka LBS/peta pada Flutter) + pelengkap dokumentasi resmi Flutter/Android oleh agen
- [x] **Langkah 6 (Batch Prompt 6 & 7):** Sub-bab 2.6 (*State of the Art* aplikasi *mobile* jemput sampah + LBS/tracking, serta aplikasi *mobile* sampah + gamifikasi/insentif/ekonomi sirkular) -> penyusunan matriks perbandingan + analisis *research gap*
- [x] **Langkah 7 (Finalisasi Bab II):** Review menyeluruh keselarasan Bab I dan Bab II, pemeriksaan aturan `antislop-copywriting`, dan kompilasi `./scripts/build_pdf.sh`

---

## 4. Daftar Prompt Siap Pakai untuk Consensus AI

> **Instruksi Pemakaian:** Salin blok teks di dalam kotak kode satu per satu ke Consensus AI (aktifkan mode penelusuran mendalam / *Pro* atau *Synthesize* jika tersedia). Jika ada DOI yang terpotong pada hasil Consensus AI, buka tautan paper pada daftar sumber Consensus AI lalu salin DOI/URL aslinya sebelum dikirim balik.

### Prompt 1: Sub-bab 2.1: Digital *Doorstep Waste Pickup*, *Circular Economy*, dan *Waste Donation* (Sedekah Sampah)
**Target:** Melengkapi 7 paper Bab I dengan 3-4 paper 2021-2026 mengenai digitalisasi penjemputan sampah (*on-demand pickup*), pemisahan organik-anorganik komunitas, serta model donasi sampah sukarela tanpa imbalan tunai (*sedekah sampah* / pro-social waste collection).

```text
Find peer-reviewed journal articles and conference papers published between 2021 and 2026 on:
1. Digitalization of household waste collection using mobile-based on-demand doorstep pickup services, including operational challenges in routing and separate collection streams (organic vs inorganic waste).
2. Community-based waste banks and pro-social or voluntary waste donation models (such as "sedekah sampah" or non-monetary community waste philanthropy) in circular economy ecosystems.

Please focus on empirical studies, system evaluations, or systematic reviews (especially including Indonesia or developing countries contexts where relevant).

For EVERY cited paper, strictly provide:
- Complete Authors, Year, Full Title, Journal/Conference Name, Volume, Issue, Pages, and exact DOI or publisher URL.
- Study objective, methodology, sample size/location, and key quantitative or qualitative findings.
- Do NOT invent or guess any bibliographic fields or DOIs; omit a paper if its metadata is incomplete.
```

### Prompt 2: Sub-bab 2.2: *Circular Smart Farming* & Biokonversi Sampah Organik via Maggot BSF
**Target:** Mendapatkan 4-5 paper 2021-2026 yang menjadi dasar ilmiah integrasi *Smart Farming* (IoT, energi terbarukan/solar, akuaponik/hidroponik, peternakan) dengan pengolahan sampah organik rumah tangga menggunakan *Black Soldier Fly* (maggot BSF) dalam siklus *circular economy*.

```text
Find peer-reviewed journal articles published between 2021 and 2026 covering:
1. Concept, architecture, and benefits of IoT-enabled Smart Farming and solar-powered circular agriculture ecosystems integrating poultry, aquaculture/aquaponics, hydroponics, and crop farming.
2. Organic household or food waste bioconversion using Black Soldier Fly (Hermetia illucens / maggot) larvae to produce animal/fish feed and organic fertilizer (frass/kasgot) within a closed-loop circular economy, including greenhouse gas / methane avoidance benefits.

For EVERY cited paper, strictly provide:
- Complete Authors, Year, Full Title, Journal Name, Volume, Issue, Pages, and exact DOI or publisher URL.
- Clear definitions, system components or process flow, and concrete empirical/experimental findings.
- Only include real, verifiable papers from 2021-2026 with exact DOIs.
```

### Prompt 3: Sub-bab 2.3: *Location-Based Services* (LBS), GPS Seluler, dan *Real-Time Driver Tracking*
**Target:** Mendapatkan 4-5 paper 2021-2026 tentang konsep arsitektur *Location-Based Services* (LBS), akurasi/pemanfaatan GPS smartphone untuk penentuan koordinat penjemputan, serta mekanisme *real-time GPS tracking* kendaraan pengangkut sampah atau layanan kurir *on-demand*.

```text
Find peer-reviewed journal articles or IEEE/ACM/Springer/Elsevier conference papers published between 2021 and 2026 on:
1. Location-Based Services (LBS) architecture and mobile GPS geolocation accuracy in urban and semi-urban Android applications for on-demand pickup/delivery booking.
2. Real-time GPS tracking systems for waste collection vehicles or on-demand pickup drivers, including real-time status synchronization (WebSockets, MQTT, REST polling, or Firebase/cloud telemetry) and map-based user feedback.

For EVERY cited paper, strictly provide:
- Complete Authors, Year, Full Title, Journal/Conference Name, Volume, Issue, Pages, and exact DOI or publisher URL.
- Architecture details, communication protocols/algorithms mentioned, evaluation metrics (e.g., latency, GPS accuracy, usability), and key conclusions.
- Only cite verifiable 2021-2026 papers with exact DOIs.
```

### Prompt 4: Sub-bab 2.4: Teori Gamifikasi, Kerangka Kerja, dan Motivasi Perilaku Pro-Lingkungan
**Target:** Mendapatkan 4-5 paper 2021-2026 (plus konfirmasi teori dasar seperti *Octalysis*/MDA/Self-Determination Theory yang dirujuk dalam review tersebut) tentang penerapan mekanika poin, *level*, dan *badge/reward* untuk mendorong perilaku daur ulang dan pemilahan sampah masyarakat.

```text
Find peer-reviewed journal articles and systematic reviews published between 2021 and 2026 on:
1. Gamification in household waste sorting, recycling, and pro-environmental behavior change, specifically evaluating game mechanics such as points, levels, badges/rewards, and feedback loops.
2. Theoretical frameworks commonly used to design eco-gamification systems (such as Self-Determination Theory, Octalysis, or MDA framework) and how intrinsic vs extrinsic motivation sustains long-term citizen participation without causing drop-off after rewards end.

For EVERY cited paper, strictly provide:
- Complete Authors, Year, Full Title, Journal/Conference Name, Volume, Issue, Pages, and exact DOI or publisher URL.
- Theoretical framework used, gamification mechanics evaluated, empirical sample/context, and key findings (including limitations or negative effects if reported).
- Also note the seminal original citation (author, year, title) if a 2021-2026 review defines MDA, Octalysis, or Deterding's gamification definition.
```

### Prompt 5: Sub-bab 2.5: Studi Ilmiah *Framework* Flutter pada Aplikasi Android & LBS
**Target:** Mendapatkan 3-4 paper 2021-2026 tentang arsitektur, kinerja, serta penggunaan *framework* Flutter pada pengembangan aplikasi Android (khususnya aplikasi yang menggunakan peta digital, GPS/LBS, atau pemantauan *real-time*). Setelah Prompt 5 selesai, agen akan melengkapinya dengan dokumentasi resmi Flutter, Dart, dan Android Developers.

```text
Find peer-reviewed journal articles or engineering conference papers published between 2021 and 2026 on:
1. Architecture, cross-platform rendering performance, and developer/UI efficiency of the Flutter framework (Dart) on Android devices compared to native Android or other mobile frameworks.
2. Implementation studies using Flutter for Android mobile applications involving GPS geolocation, Location-Based Services (LBS), real-time tracking, or interactive gamified user interfaces.

For EVERY cited paper, strictly provide:
- Complete Authors, Year, Full Title, Journal/Conference Name, Volume, Issue, Pages, and exact DOI or publisher URL.
- Technical findings, benchmark metrics (CPU, memory, frame rate, build/UI responsiveness if measured), and conclusions.
- Only cite verifiable 2021-2026 papers with exact DOIs.
```

### Prompt 6: Sub-bab 2.6 (*State of the Art* Bagian A): Aplikasi *Mobile* Penjemputan Sampah Berbasis Lokasi/GPS
**Target:** Mendapatkan minimal 4-5 studi implementasi nyata (2021-2026) mengenai aplikasi *mobile* pengelolaan atau penjemputan sampah berbasis LBS/GPS atau pelacakan kurir untuk diisi ke matriks *State of the Art*.

```text
Find peer-reviewed studies and engineering papers published between 2021 and 2026 that design, build, and evaluate mobile applications (Android or Flutter) for household waste pickup / smart waste collection using GPS or Location-Based Services (LBS) and real-time pickup status or driver tracking.

For EACH mobile application study, provide a structured breakdown:
1. Full citation metadata (Authors, Year, Title, Journal/Conference, Volume, Issue, Pages, DOI/URL).
2. Mobile platform/tech stack used (e.g., Flutter, native Android, React Native, Google Maps API, Firebase/backend).
3. Core pickup and LBS/tracking features implemented (e.g., doorstep booking, driver GPS tracking, route optimization).
4. Evaluation method and results (e.g., Black-Box testing, System Usability Scale / SUS score, User Acceptance Testing / UAT, or field pilot metrics).
5. Key limitations or gaps reported by the authors (e.g., lack of gamification, no circular agriculture produce exchange, no volunteer/donation pickup mode).
```

### Prompt 7: Sub-bab 2.6 (*State of the Art* Bagian B): Aplikasi *Mobile* Sampah dengan Gamifikasi, Poin Barter, dan Ekonomi Sirkular
**Target:** Mendapatkan minimal 4-5 studi implementasi atau eksperimen aplikasi *mobile* (2021-2026) yang menggabungkan pengelolaan sampah/bank sampah dengan gamifikasi (poin, *level*, *badge*) atau penukaran barang/hasil pertanian dalam ekosistem ekonomi sirkular.

```text
Find peer-reviewed studies and conference papers published between 2021 and 2026 that design, implement, or evaluate gamified mobile applications for waste sorting, digital waste banks, or circular economy participation (using points, levels, badges, or reward redemption/barter with goods or local agricultural products).

For EACH study, provide a structured breakdown:
1. Full citation metadata (Authors, Year, Title, Journal/Conference, Volume, Issue, Pages, DOI/URL).
2. Platform/technology and gamification mechanics implemented (points, levels, badges, leaderboards, reward redemption).
3. Whether it includes doorstep GPS pickup or live driver tracking, and whether rewards link to agricultural/smart farming produce.
4. Testing/evaluation method and empirical results (SUS, UAT, behavioral change metrics, user engagement).
5. Reported limitations and research gaps.
```

---

## 5. Daftar Periksa Pengembalian Hasil dari Consensus AI
Sebelum menempelkan hasil setiap prompt ke obrolan, pastikan hasil tersebut memuat:
1. Daftar paper tahun **2021-2026** (kecuali rujukan teori klasik yang memang diminta pada Prompt 4).
2. Setiap klaim/angka dilengkapi **DOI atau URL penerbit** yang jelas agar agen dapat memverifikasi dan membuat entri `.bib` yang valid.
3. Jika hasil dari Consensus AI terasa kurang banyak (misalnya kurang dari 4 paper relevan pada satu *prompt*), jalankan ulang satu sub-topik spesifiknya sebelum lanjut ke batch berikutnya.
