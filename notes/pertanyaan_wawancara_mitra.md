# Daftar Pertanyaan Wawancara Mitra (Komunitas ASA Sumenep)

Dokumen ini berisi bank pertanyaan wawancara untuk Komunitas ASA Sumenep dan perwakilan masyarakat sasaran. Pertanyaan yang sudah memiliki data pada papan FigJam *Smart Solar Farming 2026-27 (FINCAPES)* (bagian `Mobile` dan catatan ekosistem terkait) telah ditandai centang (`[x]`) beserta ringkasan jawabannya, sedangkan pertanyaan yang belum terjawab tetap terbuka (`[ ]`) untuk ditanyakan saat wawancara lapangan.

**Ringkasan Konteks Proyek dari FigJam:**
- **Posisi Pengembangan:** Aplikasi *JemputSampah* tercatat sebagai prioritas kedua dengan target minggu ke-3 Agustus (`Target Week 3 Ags`), dalam linimasa proyek Mei 2026 sampai Februari 2027.
- **Status Pengisian:** 10 pertanyaan telah terjawab dari data rancangan FigJam (`[x]`), 4 pertanyaan memiliki catatan awal atau temuan konflik yang perlu dikonfirmasi (`[ ]`), dan sisanya memerlukan validasi langsung di lapangan.

## Panduan Kode Tag
- `[Bab I]` : Penguat bukti kondisi lapangan pada Latar Belakang (khususnya Paragraf 2 yang masih disorot kuning).
- `[Bab II]` : Gambaran ekosistem mitra dan konteks *Smart Farming* lokal.
- `[Bab III]` : Bahan Analisis Kebutuhan Mitra, Deskripsi Sistem, serta rencana evaluasi.
- `[Desain Sistem]` : Penentu aturan bisnis, peran pengguna (*role*), struktur basis data, dan antarmuka Flutter.

## A. Wilayah Penerapan, Profil Komunitas, dan Peran (*Role*) Mitra
*Target narasumber: Ketua / Pengurus Inti Komunitas ASA Sumenep*

- [x] Rencananya aplikasi ini akan diterapkan di daerah mana saja (desa, kelurahan, atau kecamatan tertentu di Kabupaten Sumenep), dan berapa luas cakupan radius layanannya? `[Bab I]` `[Bab III]`
  - **Jawaban (FigJam):** Berada di **Kabupaten Sumenep** dengan dua titik pengumpulan (*pool*), yaitu **Lenteng** (lokasi lahan *Smart Farming* untuk sampah organik) dan **Kota Sumenep** (*pool* sampah anorganik di DLH Kota Sumenep), serta target kerja sama dengan hotel, restoran, dan warung. *(Belum tercantum di FigJam: daftar desa atau kelurahan sasaran dan batas radius layanan dalam kilometer.)*
- [ ] Mengapa daerah tersebut dipilih sebagai lokasi awal penerapan, dan berapa perkiraan jumlah rumah tangga atau calon pengguna di wilayah tersebut? `[Bab I]` `[Bab III]`
- [x] Apakah Komunitas ASA Sumenep sudah memiliki tim atau mitra internal yang memegang masing-masing *role* berikut: admin pengelola aplikasi, petugas penjemput sampah, serta pengelola unit *Smart Farming*? `[Bab III]` `[Desain Sistem]`
  - **Jawaban (FigJam):** Struktur *role* sistem sudah terpetakan pada papan *Mobile* dan *Web*, yaitu **Masyarakat Umum (penjual sampah)**, **Driver *pickup* sampah** (pengendara Viar), dan **Admin** (terintegrasi dengan web *Smart Farming*), serta pada sisi pengelolaan ekosistem terdapat **Admin Komunitas**, **Petani Lokal (*Daily Operator*)**, dan **Manajerial (*Strategic Decision Maker*)**. *(Belum tercantum di FigJam: nama personel lapangan dari Komunitas ASA Sumenep yang ditunjuk memegang tiap peran.)*
- [ ] Jika pembagian *role* tersebut belum lengkap, siapa saja yang akan ditunjuk untuk mengoperasikan sistem dari sisi pengelola/komunitas saat uji coba maupun implementasi? `[Bab III]` `[Desain Sistem]`
- [ ] Bagaimana struktur organisasi Komunitas ASA Sumenep saat ini, termasuk sejak kapan komunitas beroperasi dan berapa jumlah pengurus aktifnya? `[Bab I]` `[Bab II]`
- [x] Apakah Komunitas ASA Sumenep bekerja sama dengan pihak eksternal lain (misalnya perangkat desa, RT/RW, bank sampah unit, atau pengepul anorganik) dalam alur pengumpulan sampahnya? `[Bab III]` `[Desain Sistem]`
  - **Jawaban (FigJam):** Bekerja sama dengan **DLH Kota Sumenep** sebagai *pool* sampah anorganik, serta dengan **hotel, restoran, warung, dan mitra sejenis** sebagai pemasok sampah organik dengan skema biaya retribusi. *(Perlu konfirmasi apakah ada kerja sama tambahan dengan RT/RW, pemerintah desa, atau bank sampah unit.)*
- [x] Di mana lokasi titik pusat pengumpulan sampah dan lokasi kebun/peternakan *Smart Farming* Komunitas ASA Sumenep berada (untuk acuan titik pusat peta dan estimasi jarak)? `[Desain Sistem]`
  - **Jawaban (FigJam):** Titik pusat pengumpulan sampah organik sekaligus lokasi lahan *Smart Farming* berada di **Lenteng**, sedangkan titik pusat pengumpulan sampah anorganik berada di **DLH Kota Sumenep**. *(Koordinat GPS tepat untuk kedua lokasi belum tercantum di FigJam.)*

## B. Kondisi Riil Pengelolaan Sampah Masyarakat Saat Ini
*Target narasumber: Pengurus Komunitas & Perwakilan Warga Daerah Sasaran*

- [ ] Bagaimana kondisi riil pengelolaan sampah yang saat ini dilakukan oleh masyarakat di daerah rencana implementasi aplikasi? `[Bab I]` `[Bab III]`
- [ ] Apakah masyarakat saat ini sudah terbiasa memilah sampah organik dan anorganik dari rumah, atau masih mencampurnya menjadi satu? `[Bab I]`
- [ ] Menurut pengamatan komunitas dan warga, apa penyebab utama masyarakat masih enggan atau belum konsisten memilah sampah dari rumah? `[Bab I]` `[Bab III]`
- [ ] Bagaimana cara warga menyetorkan atau meminta penjemputan sampah ke Komunitas ASA Sumenep saat ini (misalnya lewat WhatsApp, telepon, diantar sendiri, atau jadwal keliling rutin)? `[Bab I]` `[Bab III]`
- [ ] Kendala apa saja yang paling sering terjadi pada proses manual tersebut (misalnya pesan terlewat, pencatatan tercecer, miskomunikasi jadwal, atau lokasi rumah sulit ditemukan)? `[Bab I]` `[Bab III]`
- [ ] Berapa kali rata-rata penjemputan atau pengumpulan sampah berlangsung dalam seminggu atau sebulan saat ini, dan berapa kisaran volume sampah yang terkumpul? `[Bab I]` `[Bab III]`
- [ ] Apakah warga pernah mengeluhkan ketidakpastian jam kedatangan petugas penjemput atau jauhnya titik penampungan sampah? `[Bab I]`
- [ ] Apa motivasi utama yang selama ini mendorong warga yang sudah aktif untuk mau memilah sampah? `[Bab I]` `[Bab III]`

## C. Alur Penjemputan dan Layanan Berbasis Lokasi (LBS/GPS)
*Target narasumber: Petugas Penjemput & Admin Komunitas*

- [ ] Bagaimana alur yang diinginkan untuk pengajuan penjemputan: apakah warga bisa mengajukan penjemputan kapan saja (*on-demand doorstep booking*), memilih slot jadwal tertentu, atau gabungan keduanya? `[Bab III]` `[Desain Sistem]`
- [ ] Jam operasional dan hari apa saja petugas tersedia untuk melakukan penjemputan sampah ke rumah warga? `[Desain Sistem]`
- [x] Apakah ada syarat minimal berat atau jumlah kantong sampah agar pengajuan penjemputan dapat dilayani oleh petugas? `[Desain Sistem]`
  - **Jawaban (FigJam):** Penjemputan reguler mensyaratkan berat minimal **5 kg** (untuk botol plastik, kertas, dan kardus) dan **2-3 kg** khusus untuk gelas plastik. Selain itu, tersedia **fitur sedekah sampah** yang bersifat bebas tanpa batas minimal *pickup*.
- [x] Jenis sampah rumah tangga apa saja yang diterima untuk dijemput (organik sisa dapur, daun, plastik, kardus, botol kaca, logam), dan apakah perlu dipisahkan per kategori saat pengajuan? `[Bab III]` `[Desain Sistem]`
  - **Jawaban (FigJam):** Sampah dibagi menjadi dua kategori utama: (1) **Organik**, antara lain sisa sayur atau buah dan pasokan kerja sama hotel/restoran/warung; (2) **Anorganik**, meliputi **botol plastik, kertas, kardus, dan gelas plastik**. *(Perlu konfirmasi apakah kaca, logam, atau residu lain juga diterima.)*
- [ ] Informasi apa saja yang wajib diisi warga saat mengajukan penjemputan (misalnya kategori sampah, estimasi berat, foto kondisi sampah, catatan patokan alamat, serta titik koordinat GPS)? `[Desain Sistem]`
- [ ] Bagaimana kendala penentuan titik lokasi di lapangan saat ini (misalnya gang sempit, rumah tanpa nomor, atau perbedaan alamat KTP dengan alamat tinggal)? `[Bab III]` `[Desain Sistem]`
- [ ] Bagaimana alur tugas petugas sejak pengajuan masuk hingga selesai: apakah petugas memilih sendiri permintaan penjemputan atau ditugaskan oleh admin? `[Desain Sistem]`
  - **Catatan Awal (FigJam):** Diketahui petugas penjemput menggunakan kendaraan **Viar** untuk mengambil permintaan *pickup* dari masyarakat, namun mekanisme pembagian order (*self-claim* oleh *driver* atau penugasan oleh admin) belum dirinci di FigJam.
- [ ] Status penjemputan apa saja yang perlu ditampilkan secara *real-time* kepada warga (misalnya: Menunggu Konfirmasi, Dijadwalkan, Petugas Menuju Lokasi, Selesai Ditimbang, Dibatalkan)? `[Bab III]` `[Desain Sistem]`
- [x] Untuk pemantauan status, apakah cukup pembaruan status bertahap oleh petugas beserta estimasi kedatangan, atau perlu pelacakan posisi petugas di peta secara langsung (*live tracking*)? `[Desain Sistem]`
  - **Jawaban (FigJam):** Diperlukan pelacakan posisi langsung karena papan FigJam secara eksplisit mencantumkan kebutuhan **fitur GPS untuk *tracking* driver Viar**.
- [ ] Bagaimana petugas memverifikasi jenis dan berat sampah saat tiba di rumah warga (apakah membawa timbangan portabel, mencatat berat di aplikasi petugas, serta mengunggah foto bukti)? `[Bab III]` `[Desain Sistem]`
- [ ] Bagaimana penanganan jika terjadi pembatalan penjemputan dari sisi warga maupun petugas (misalnya rumah kosong, hujan deras, atau sampah tercampur/tidak sesuai)? `[Desain Sistem]`
- [ ] Bagaimana kondisi kekuatan sinyal internet seluler dan akurasi GPS di daerah rencana implementasi aplikasi? `[Bab III]` `[Desain Sistem]`

## D. Ekosistem *Smart Farming* dan Siklus *Circular Economy*
*Target narasumber: Pengelola Unit Smart Farming & Ketua Komunitas*

- [x] Unit produksi *Smart Farming* apa saja yang saat ini dijalankan oleh Komunitas ASA Sumenep (misalnya hidroponik sayuran, peternakan ayam petelur, budidaya magot, atau pengolahan kompos)? `[Bab I]` `[Bab II]`
  - **Jawaban (FigJam):** Berdasarkan catatan pembimbing dan rancangan sistem pada FigJam, unit ekosistem terdiri atas **Smart Chicken** (ayam petelur/pedaging), **Smart Maggot**, **Smart Hydroponic** (antara lain selada), **Smart CatFish / Smart Aquaponic** (budidaya lele), **Smart Corn** (lahan jagung 3 zona umur tanam), serta **Smart Energy (PLTS) dan Water (Tandon air)**. *(Perlu verifikasi unit mana saja yang sudah beroperasi fisik di lokasi mitra dan mana yang masih tahap pembangunan.)*
- [x] Bagaimana alur nyata pemanfaatan sampah organik dan anorganik yang terkumpul dari masyarakat di dalam ekosistem ASA Sumenep? `[Bab I]` `[Bab III]`
  - **Jawaban (FigJam):** Sampah **organik** disalurkan ke *pool* **Lenteng (Lahan Smart Farming)** dan ditimbang sebelum masuk ke **Zona Smart Maggot** untuk diuraikan menjadi maggot dan kasgot (sekaligus menghitung *Methane Avoidance Score* dari selisih berat input dan sisa), lalu hasil panen maggot dimanfaatkan sebagai **pakan ayam dan ikan**. Sampah **anorganik** disalurkan ke *pool* **DLH Kota Sumenep**.
- [ ] Seberapa besar ketergantungan unit *Smart Farming* terhadap pasokan sampah terpilah dari warga saat ini, dan kendala apa yang muncul jika pasokan kurang? `[Bab I]`
- [x] Produk hasil *Smart Farming* apa saja yang nantinya boleh ditukarkan dengan poin oleh warga (misalnya jenis sayuran tertentu, telur, pupuk kompos, atau bibit tanaman)? `[Bab I]` `[Desain Sistem]`
  - **Jawaban (FigJam):** Produk hasil panen *Smart Farming* yang dicantumkan pada cabang sistem barter terdiri atas **telur**, **ikan**, dan **sayuran hidroponik**.
- [ ] Bagaimana ketersediaan stok dan masa panen produk tersebut: apakah stok selalu tersedia setiap hari atau mengikuti jadwal panen berkala? `[Desain Sistem]`
- [ ] Jika stok produk tertentu sedang habis, apakah produk disembunyikan dari katalog atau warga dapat melakukan pemesanan (*pre-order*) menggunakan poin? `[Desain Sistem]`
- [ ] Bagaimana cara warga menerima produk hasil penukaran poin (diambil langsung ke lokasi kebun/markas ASA Sumenep atau diantarkan oleh petugas saat jadwal penjemputan sampah)? `[Bab III]` `[Desain Sistem]`

## E. Aturan Poin, Gamifikasi (*Level* & *Badge/Reward*), dan Penukaran
*Target narasumber: Pengurus Komunitas & Pengelola Smart Farming*

- [ ] Apakah komunitas sudah memiliki skema nilai poin atau nilai tukar per kilogram untuk setiap jenis sampah (organik dan anorganik), atau masih perlu dirancang bersama dalam penelitian ini? `[Bab III]` `[Desain Sistem]`
  - **Catatan Awal (FigJam):** Pada cabang *driver* tercatat ketentuan **biaya operasional 20-30% dari harga total barter sampah**, sedangkan rincian tabel konversi poin atau nilai per kilogram tiap jenis sampah belum tercantum.
- [ ] Apakah pemberian poin dibedakan berdasarkan kualitas pemilahan (misalnya sampah bersih/terpilah rapi mendapat poin lebih tinggi dibanding sampah tercampur)? `[Desain Sistem]`
- [ ] Bagaimana patokan harga poin untuk tiap produk *Smart Farming* di katalog (misalnya berapa poin untuk satu ikat sayur atau satu kilogram/butir telur)? `[Desain Sistem]`
- [ ] Apa saja tingkatan (*level*) pengguna yang sesuai dengan budaya warga setempat (misalnya penamaan *level* dan syarat jumlah poin atau frekuensi setor untuk naik *level*)? `[Bab III]` `[Desain Sistem]`
- [ ] Penghargaan (*badge/reward*) apa yang paling relevan diberikan kepada pengguna (misalnya lencana setor pertama, konsisten mingguan, pemilah organik aktif, atau bonus poin saat naik *level*)? `[Desain Sistem]`
- [ ] Apakah kenaikan *level* hanya bersifat reputasi/pencapaian atau disertai keuntungan tambahan (misalnya prioritas jadwal penjemputan atau potongan poin penukaran produk)? `[Desain Sistem]`
- [ ] Apakah poin pengguna memiliki masa berlaku (*expired*) atau berlaku selamanya selama akun aktif? `[Desain Sistem]`
- [ ] Apakah penukaran di dalam aplikasi dipastikan murni memakai poin internal tanpa transaksi uang tunai maupun transfer perbankan (untuk memvalidasi Batasan Masalah nomor 4)? `[Bab I]` `[Bab III]`
  - **Temuan Penting (FigJam):** Pada cabang **Sistem Barter** di FigJam tercantum tiga opsi: **Poin**, **Uang**, dan **Hasil panen smart farming**, selain adanya **biaya retribusi** (kerja sama hotel/restoran/warung) dan **biaya operasional 20-30%**. Hal ini perlu diklarifikasi dengan mitra dan dosen pembimbing agar jelas apakah opsi **Uang** dan biaya operasional dikelola secara manual/tunai di luar aplikasi sehingga tetap memenuhi Batasan Masalah nomor 4 (tanpa *payment gateway* maupun transaksi uang di dalam aplikasi).
- [ ] Apakah diperlukan bukti transaksi penukaran (misalnya kode penukaran / QR *code* / riwayat transaksi) saat warga mengambil produk dari pengelola *Smart Farming*? `[Desain Sistem]`

## F. Kondisi Perangkat dan Kesiapan Warga (Calon Pengguna Akhir)
*Target narasumber: Perwakilan Warga di Daerah Sasaran*

- [ ] Mayoritas warga di daerah sasaran menggunakan ponsel berbasis sistem operasi apa (Android atau iOS), dan bagaimana rentang spesifikasi/versi Android yang umum dipakai? `[Bab III]` `[Desain Sistem]`
  - **Catatan Awal (FigJam):** Catatan arsitektur umum pada FigJam menyebut adanya kendala daya komputasi ponsel yang rendah serta keterbatasan perangkat memadai di kalangan petani, namun survei khusus perangkat warga di Lenteng/Sumenep belum dilakukan.
- [ ] Apakah warga memiliki akses internet yang rutin (paket data pribadi atau Wi-Fi) untuk menggunakan aplikasi saat mengajukan penjemputan? `[Bab III]`
- [ ] Seberapa terbiasa warga menggunakan fitur peta digital atau penandaan titik lokasi (seperti pada Google Maps atau aplikasi ojek daring)? `[Bab III]` `[Desain Sistem]`
- [ ] Fitur apa yang paling dibutuhkan warga agar mau rutin memilah dan menyetorkan sampah melalui aplikasi? `[Bab III]`
- [ ] Apakah warga merasa nyaman jika terdapat papan peringkat (*leaderboard*) antarwarga, atau lebih menyukai tampilan capaian poin/*level* pribadi saja demi privasi? `[Desain Sistem]`
- [ ] Bagaimana preferensi bahasa dan tampilan aplikasi agar mudah dipahami oleh warga lintas usia (termasuk ibu rumah tangga atau warga yang kurang terbiasa dengan istilah berbahasa Inggris)? `[Desain Sistem]`
- [ ] Notifikasi seperti apa yang paling membantu warga saat menunggu petugas (notifikasi di dalam aplikasi, pesan pengingat, atau informasi perkiraan jam tiba)? `[Desain Sistem]`

## G. Privasi Data, Persetujuan Penelitian, dan Rencana Pengujian
*Target narasumber: Pengurus Inti Komunitas ASA Sumenep*

- [ ] Data identitas apa saja yang perlu diminta saat warga mendaftar akun di aplikasi (misalnya nama lengkap, nomor WhatsApp/telepon, alamat lengkap, dan foto profil opsional)? `[Desain Sistem]`
- [ ] Apakah ada batasan privasi terkait penyimpanan dan penayangan titik koordinat lokasi rumah warga (misalnya hanya dapat dilihat oleh admin dan petugas penjemput yang bertugas)? `[Bab III]` `[Desain Sistem]`
- [ ] Berapa perkiraan jumlah warga, petugas, dan pengurus yang bersedia dilibatkan saat uji coba aplikasi maupun pengisian kuesioner penerimaan pengguna (SUS/UAT) nanti? `[Bab III]`
- [ ] Apakah pengurus dan petugas bersedia mengikuti sesi sosialisasi atau pendampingan singkat sebelum uji coba penggunaan aplikasi dimulai? `[Bab III]`
- [ ] Apakah Komunitas ASA Sumenep menyetujui penyebutan nama komunitas serta penggunaan hasil wawancara dan data operasional non-pribadi sebagai sumber resmi dalam penyusunan proposal dan laporan skripsi? `[Bab I]` `[Bab III]`
