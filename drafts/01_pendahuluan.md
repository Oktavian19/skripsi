# Bab I Pendahuluan

## Latar Belakang

Peningkatan volume timbulan sampah seiring dengan pertambahan jumlah penduduk dan aktivitas konsumsi masyarakat telah menjadi salah satu tantangan lingkungan paling krusial di tingkat global maupun nasional. Sebagian besar sampah rumah tangga, khususnya fraksi sampah organik dan anorganik bernilai daur ulang, masih dikelola melalui pola linier konvensional (*take-make-dispose*) yang berakhir menumpuk di Tempat Pemrosesan Akhir (TPA) tanpa proses pemanfaatan kembali secara optimal [SITASI DIPERLUKAN: data timbulan sampah nasional/konsep circular economy]. Pola penanganan terbuka tersebut tidak hanya mempercepat kepenuhan kapasitas TPA dan menimbulkan emisi gas rumah kaca, tetapi juga menghilangkan potensi pemanfaatan sumber daya biologis yang terkandung di dalamnya. Oleh karena itu, diperlukan pergeseran paradigma menuju pendekatan *circular economy* (ekonomi sirkular) yang menekankan pemulihan sumber daya, daur ulang material, serta integrasi rantai nilai sampah organik dengan sektor pertanian modern (*smart farming*) guna menciptakan ekosistem regeneratif yang berkelanjutan.

Dalam tataran implementasi lokal, Komunitas ASA Sumenep hadir sebagai inisiatif berbasis masyarakat di Kabupaten Sumenep yang menggerakkan pemilahan dan pengumpulan sampah dari lingkungan sekitar. Sampah organik yang dikumpulkan oleh komunitas diproses menjadi media kompos bermutu tinggi dan pakan alternatif bernutrisi, yang kemudian dialokasikan untuk menyokong kegiatan pertanian dan peternakan terintegrasi (*smart farming*). Integrasi ini terbukti mampu menghasilkan berbagai komoditas pangan segar yang bernilai ekonomis, seperti aneka sayuran hijau hidroponik, telur ayam organik, serta hasil budidaya pertanian lainnya. Dengan demikian, kegiatan pengelolaan sampah di Komunitas ASA Sumenep tidak sekadar ditujukan untuk kebersihan lingkungan, melainkan telah menjadi fondasi siklus rantai pasok ekonomi sirkular yang produktif.

Kendati memiliki potensi dampak lingkungan dan sosial yang besar, operasional pengelolaan sampah pada Komunitas ASA Sumenep saat ini masih menghadapi sejumlah kendala mendasar. Proses pengajuan penjemputan sampah oleh warga masih dilakukan secara manual dan konvensional melalui panggilan telepon atau pesan instan, yang rentan menyebabkan pencatatan data tercecer dan miskomunikasi jadwal. Di samping itu, petugas penjemput sering kali mengalami kesulitan dalam menemukan titik koordinat penjemputan secara akurat, sehingga rute penjemputan menjadi tidak efisien dan memakan waktu operasional yang lebih lama. Ketiadaan media pemantauan status penjemputan secara *real-time* juga menimbulkan ketidakpastian bagi masyarakat terkait waktu kedatangan petugas. Permasalahan operasional tersebut kian diperberat oleh fluktuasi partisipasi warga yang cenderung menurun seiring waktu akibat ketiadaan mekanisme umpan balik dan sistem insentif langsung yang transparan dan memotivasi.

Guna mengatasi hambatan operasional dan memperkuat keterlibatan masyarakat, pemanfaatan teknologi informasi menjadi kebutuhan yang sangat strategis. Penerapan teknologi *Location-Based Service* (LBS) pada perangkat bergerak memungkinkan warga untuk menandai lokasi penjemputan sampah secara presisi berdasarkan koordinat geografis *Global Positioning System* (GPS), sekaligus memfasilitasi pelacakan status penjemputan oleh petugas maupun pengguna secara transparan. Bersamaan dengan itu, pendekatan gamifikasi (*gamification*) melalui penyematan elemen mekanika permainan—seperti perolehan poin berdasarkan kuantitas setoran sampah, kenaikan level (*leveling*), dan pencapaian penghargaan (*badges/rewards*)—dapat diintegrasikan guna membangkitkan motivasi intrinsik maupun ekstrinsik pengguna secara berkesinambungan [SITASI DIPERLUKAN: efektivitas gamifikasi dan LBS dalam pengelolaan sampah]. Nilai lebih dari ekosistem ini terletak pada mekanisme konversi poin, di mana akumulasi poin yang diperoleh warga dari penyetoran sampah dapat ditukarkan secara langsung dengan produk pangan hasil *smart farming* komunitas. Integrasi ini secara nyata merealisasikan siklus *circular economy* yang saling menguntungkan antara masyarakat pengelola sampah dan produsen pertanian lokal.

Pengembangan solusi sistem tersebut memerlukan platform aplikasi yang andal, adaptif, dan mudah diakses oleh berbagai lapisan masyarakat. *Framework* Flutter dipilih sebagai fondasi pengembangan aplikasi *mobile* karena kemampuannya dalam menghasilkan aplikasi performa tinggi (*native performance*) dari satu basis kode tunggal (*single codebase*), fleksibilitas antarmuka pengguna (*user interface*) yang konsisten, serta dukungan ekosistem pustaka yang matang untuk layanan lokasi dan pemetaan. Berdasarkan latar belakang permasalahan dan potensi solusi yang telah diuraikan, maka dilakukan penelitian berjudul **"Aplikasi Mobile Berbasis Flutter untuk Penjemputan Sampah Berbasis Lokasi dan Gamifikasi dalam Mendukung Circular Economy Smart Farming (Studi Kasus: Komunitas ASA Sumenep)"**.

## Rumusan Masalah

Berdasarkan latar belakang yang telah dipaparkan, rumusan masalah dalam penelitian ini adalah sebagai berikut:
1. Bagaimana merancang dan membangun aplikasi *mobile* berbasis Flutter dengan memanfaatkan teknologi *Location-Based Service* (LBS) untuk memfasilitasi pengajuan dan pemantauan penjemputan sampah secara akurat pada Komunitas ASA Sumenep?
2. Bagaimana mengintegrasikan mekanika gamifikasi (berupa sistem perolehan poin, kenaikan level, dan penghargaan) serta katalog penukaran produk hasil *smart farming* guna meningkatkan partisipasi masyarakat dalam pemilahan dan penyetoran sampah?
3. Bagaimana menguji fungsionalitas dan kelayakan aplikasi yang dikembangkan menggunakan pengujian sistem untuk memastikan seluruh fitur berjalan sesuai dengan kebutuhan operasional Komunitas ASA Sumenep?

## Batasan Masalah

Agar pembahasan dalam penelitian ini terarah dan ruang lingkup pengembangan sistem tidak meluas di luar tujuan utama, maka batasan masalah ditetapkan sebagai berikut:
1. Studi kasus dan implementasi penelitian berfokus secara spesifik pada wilayah operasional Komunitas ASA Sumenep, Kabupaten Sumenep.
2. Aplikasi dikembangkan menggunakan *framework* Flutter dan difokuskan untuk dijalankan pada perangkat bergerak bersistem operasi Android.
3. Fitur layanan berbasis lokasi (*Location-Based Service*) dibatasi pada penentuan titik koordinat penjemputan sampah oleh pengguna dan pembaruan status penjemputan oleh petugas secara berkala.
4. Mekanika gamifikasi dibatasi pada sistem perolehan poin berdasarkan setoran sampah, penentuan tingkatan (*level*) pengguna, pemberian lencana penghargaan (*badges*), serta katalog penukaran poin dengan produk hasil *smart farming* (sayuran segar, telur, dan produk pertanian komunitas).
5. Transaksi penukaran produk dilakukan secara digital menggunakan saldo poin internal di dalam aplikasi, tanpa melibatkan integrasi sistem pembayaran perbankan (*payment gateway*) yang memproses mata uang riil.

## Tujuan

Tujuan yang ingin dicapai melalui pelaksanaan penelitian ini adalah:
1. Menghasilkan rancang bangun aplikasi *mobile* berbasis Flutter dengan fitur *Location-Based Service* (LBS) yang mempermudah pengajuan penjemputan sampah dan pelacakan status penjemputan secara terstruktur pada Komunitas ASA Sumenep.
2. Mengintegrasikan mekanisme gamifikasi (poin, level, dan penghargaan) serta fitur penukaran poin dengan produk pangan hasil *smart farming* guna menstimulasi keaktifan dan konsistensi partisipasi masyarakat dalam menyetorkan sampah.
3. Melakukan pengujian fungsionalitas terhadap sistem yang dikembangkan guna menjamin keandalan, kesesuaian alur kerja, dan kelayakan aplikasi saat dioperasikan oleh pengguna dan petugas Komunitas ASA Sumenep.

## Manfaat

Penelitian ini diharapkan dapat memberikan manfaat secara teoritis maupun praktis sebagai berikut:

### Manfaat Teoritis
1. Memberikan kontribusi ilmiah dalam bidang rekayasa perangkat lunak *mobile*, khususnya terkait integrasi teknologi *Location-Based Service* (LBS) dan mekanika gamifikasi dalam mendukung tata kelola lingkungan berkelanjutan.
2. Menjadi sumber referensi akademik dan rujukan empiris bagi penelitian lanjutan mengenai penerapan teknologi digital untuk menggerakkan ekosistem *circular economy* yang terhubung dengan pertanian presisi (*smart farming*).

### Manfaat Praktis
1. **Bagi Komunitas ASA Sumenep**:
   - Membantu digitalisasi operasional logistik penjemputan sampah sehingga alokasi rute dan waktu petugas menjadi lebih efisien dan terorganisasi.
   - Meningkatkan volume sampah organik dan anorganik bernilai daur ulang yang terkumpul guna menjamin ketersediaan bahan baku kompos dan pakan ternak *smart farming*.
   - Menyediakan sarana promosi dan saluran distribusi langsung bagi produk-produk hasil panen pertanian komunitas kepada masyarakat luas.
2. **Bagi Masyarakat (Pengguna)**:
   - Memberikan kemudahan dan kepastian dalam mengajukan layanan penjemputan sampah dari rumah tanpa harus mengantarkan secara mandiri ke lokasi penampungan.
   - Memperoleh insentif konkret dan bernilai ekonomi berupa bahan pangan sehat dan bergizi (sayuran, telur, hasil tani) melalui penukaran poin hasil penyetoran sampah.
   - Menumbuhkan kesadaran dan kebiasaan positif dalam pemilahan sampah rumah tangga melalui pengalaman interaktif yang menyenangkan dari fitur gamifikasi.
3. **Bagi Peneliti**:
   - Menerapkan pengetahuan teoritis ke dalam perancangan aplikasi *mobile* nyata berbasis Flutter dan arsitektur layanan berbasis lokasi.
   - Mengasah keahlian dalam merancang sistem gamifikasi interaktif dan mengevaluasi penerapannya dalam penyelesaian masalah sosial-lingkungan di masyarakat.
