# Changelog

Semua perubahan penting pada proyek ini akan didokumentasikan dalam file ini.

Format berdasarkan [Keep a Changelog](https://keepachangelog.com/id/1.0.0/),
dan proyek ini mengikuti [Semantic Versioning](https://semver.org/lang/id/).

## [Unreleased]
### Added
- Statistik pemain diperbarui: 30 profil skuad di-scrape ulang dari halaman pemain iLeague (`--refresh` di `.scratch/scrape_ileague_2026_27_details.py`, URL dengan apostrof ikut di-encode) dan `derive-player-stats.js` membetulkan event yang memakai nama lengkap ("IQBAL TRI SAPUTRA") agar masuk ke bucket lineup ("IQBAL") serta mengabaikan event pergantian. Hasilnya IQBAL 7 main/3 gol, SEHABUDIN 8 main/1 gol/1 kuning, ROMEO 8 main/1 gol; total 125 penampilan dan 5 gol musim 2026-27. Baris ganda transfer di iLeague (Syarful dan Amir Hamzah) dibersihkan: angka klub lama dipertahankan, baris Persibo dibuat 0 sampai bermain.
- Klasemen 2026-27 disegarkan dari `/table/index` iLeague setelah laga tunda Putra Sang Fajar 2-0 Persipa (13 Desember): semua tim Grup B kini 8 laga. Gresik United dan Putra Sang Fajar sama-sama 16 poin (Gresik puncak karena selisih gol), Persika 14, Persiba Bantul 11, Persibo 9 di peringkat 5, Persibangga 8, Persinga 6, Persipa 3 setelah potongan poin. Scraper `.scratch/scrape_ileague.py` kini membuang tanda `*` di belakang nama klub pada tabel live. Poster `klasemen-grup-b.png` dan caption #19 di `social/captions.md` diperbarui.
- Klasemen 2026-27 disegarkan dari `/table/index` iLeague malam 12 Desember: hasil Persika vs Persiba Bantul (1-2) mengubah papan tengah Grup B — Persiba Bantul naik ke peringkat 4 dengan 11 poin (8 laga), Persibo turun ke peringkat 5 dengan 9 poin, Persika tetap peringkat 2 dengan 14 poin (8 laga). Gresik United tetap puncak dengan 16 poin. Grup A dan C tidak berubah dari scrape pukul 18:01. Poster `klasemen-grup-b.png` dirender ulang: 31 laga berlalu, Persibo 9 poin di peringkat 5. Caption #19 di `social/captions.md` ditulis ulang: Persiba menang di Karanganyar, Persibo turun ke peringkat 5, berikutnya menjamu Putra Sang Fajar 17 Desember.
- Klasemen 2026-27 disegarkan dari `/table/index` iLeague setelah matchday 8 (12 Desember): Grup B Gresik United 16 poin (8 laga), Persika 14 (7 laga), Putra Sang Fajar 13 (7), Persibo 9 (peringkat 4, seri 0-0 lawan Gresik di Gelora Joko Samudro), Persiba Bantul 8 (7), Persibangga 8 (8), Persinga 6 (8), Persipa 3 (7, potongan poin "PERSIPA (-3)"). Grup A dan C ikut maju ke laga terakhir masing-masing. Poster `klasemen-grup-b.png` dirender ulang: 30 laga berlalu, Persibo 9 poin di peringkat 4. Caption #19 di `social/captions.md` ditulis ulang untuk matchday 8 (Gresik 16 poin di puncak, Persibo seri di Gresik dan tetap peringkat 4, berikutnya menjamu Putra Sang Fajar 17 Desember).
- Klasemen 2026-27 disegarkan lewat `.scratch/scrape_ileague.py` setelah matchday 7. Grup B: Gresik United 15 poin (7 laga), Persika 14, Putra Sang Fajar 13, Persibo 8 (peringkat 4, selisih -1 setelah kalah 0-1 dari Persika pada 8 Desember), Persiba Bantul 8, Persibangga 7, Persinga 5, Persipa 3 — sumber menuliskan pengurangan poin "PERSIPA (-3)". Poster `klasemen-grup-b.png` dirender ulang: 28 laga berlalu, Persibo 8 poin di peringkat 4. Caption #19 di `social/captions.md` ditulis ulang untuk matchday 7 (Gresik 15 poin di puncak, Persibo 8 di peringkat 4, berikutnya tandang ke Gresik 12 Desember).
- Match report resmi PERSIBO Bojonegoro–PERSIBA Bantul (4 Desember) masuk `matchDetails.json` dari lembar pertandingan panitia: skor 2-1, gol IQBAL TRI SAPUTRA 26' dan 80', VENGKO ARMEDYA 54' (live mencatat 53'). Kartu kuning: ADI PURNAMA 50', SEHABUDIN 90+1' (Persibo); LORENZO 39', FACHRIZAL 45', AULIA WIRAWAN 52', VENGKO 90+9', FACHRIZAL 90+10' (Persiba). Kartu merah: FACHRIZAL 90+10' (kuning kedua). ELVATEEH keluar menit 33' digantikan ALDITO, bukan kartu: aplikasi mencatat 6 kartu kuning Persiba, lembar resmi hanya 5, dan statistik mengikuti lembar resmi. Sepuluh pergantian, dua di antaranya HT dicatat 46' agar urut sebelum gol Vengko. Statistik dari tangkapan layar iLeague: serangan 79-76, serangan berbahaya 80-56, penguasaan bola 55-45, tembakan 17-6, tepat sasaran 10-4, meleset 7-2, sudut 1-1, offside 0-0. Fixture 4 Desember ditandai COMPLETED 2:1. Klasemen Grup B disegarkan dari `/table/index`: Putra Sang Fajar 13, Gresik United 12, Persika 11, Persibo 8 (peringkat 4), Persibangga 7, Persinga dan Persiba 5 (peringkat 6 dan 7), Persipa 3. Poster `klasemen-grup-b.png` dan caption nomor 19 dirender ulang (24 laga berlalu), sekalian dengan poster `lineup-persiba.png`, `hasil-persiba-babak1.png`, `hasil-persiba.png`, dan caption nomor 22-24.
- Klasemen 2026-27 disegarkan lewat `.scratch/scrape_ileague.py` setelah matchday 4. Grup B: Putra Sang Fajar 12 poin (4 laga), Persika 7, Gresik United 6, Persinga dan Persibangga 4, Persipa 2, Persibo 2 (peringkat 7, selisih -2), Persiba Bantul 2. Grup A dan C ikut maju ke matchday 4 sebagian. Fixtures Persibo bertambah sampai 21 Januari; waktu kick-off laga selesai dipertahankan dari file lama, dan `teams.json` sekalian membetulkan `ileague_url` ber-underscore ganda. Poster `klasemen-grup-b.png` dirender ulang: 15 laga berlalu, Persibo 2 poin di peringkat 7.
- Match report resmi Putra Sang Fajar–Persibo (26 November) masuk `matchDetails.json`: skor 1-0, gol KOMAR menit 50' (live mencatat 49'), kartu kuning ATHALLAH 36' / JOHAN YOGA 70' / ANGGER 76', sepuluh pergantian (dua pergantian HT PSF dicatat 46' agar urut sebelum gol), 733 penonton. Statistik dari AiScore: serangan 78-93, serangan berbahaya 46-83, penguasaan bola 45-55, tembakan ke gawang 3-2, meleset 4-3. Fixture 26 November ditandai COMPLETED 1:0 supaya beranda memuat hasil terakhir; poster `hasil-putra-sang-fajar.png` dan caption nomor 18 ikut memakai menit resmi 50'.
- Lineup laga 26 November masuk `matchDetails.json` dari e-start list panitia: XI dan cadangan PUTRA SANG FAJAR FC serta PERSIBO Bojonegoro, pelatih, dan perangkat laga (wasit RISMAN, S.PD). Skor dibiarkan kosong sampai laga selesai; scrape iLeague berikutnya akan menimpanya. Persibo turun 4-2-3-1: Rifaldi, Aaron Y, dan Jojo masuk XI, Rangga, J. Latuconsina, dan Sehabudin ke bangku. Poster `lineup-putra-sang-fajar.png` dan caption nomor 17 ikut dibuat. Pitch poster kini bisa digambar per baris formasi lewat field `lines` — empat grup posisi lama selalu jadi 3-3-4-1 — sementara job tanpa `lines` tetap memakai grup posisi dan poster 4-3-3 sebelumnya tidak berubah.
- Klasemen 2026-27 disegarkan dari `/table/index` iLeague: Grup A dan C naik ke matchday 3 (sebelumnya baru 2 laga), Grup B form Persika jadi W D W dan Persinga D L L. Data lama Grup A/C bertanggal 18 November. Sumber tunggal ini memuat gol, selisih, form, dan poin sekaligus, jadi `scrape_standings` di `.scratch/scrape_ileague.py` dipindah ke sana: `/embed/gotowilayah` kini selalu membalas Grup A walau `wilayah` diganti, sehingga grup B dan C tidak pernah terambil.
- Poster prediksi Putra Sang Fajar vs Persibo (26 November, matchday 4) dalam tiga slide: prediksi skor 1-1, perbandingan tiga laga (poin 2 vs 9, kemenangan 0 vs 3, gol 2 vs 5, kartu kuning 6 vs 8), dan kunci pertandingan. Isi deck kini tinggal data: `src/data/prediksiDecks.ts` menyimpan dua deck (`gresik`, `psf`), `src/pages/sosmed/prediksi/[slide].astro` merender keduanya, dan `prediksi-psf-1..3` masuk `social/posts.json`. Deck dipisah dari halaman karena `getStaticPaths` dievaluasi di luar scope frontmatter Astro. Caption carousel ada di `social/captions.md` nomor 16, tanpa angka odds karena situs memakai AdSense.
- Match report resmi laga Persibangga–Persibo (18 November) masuk `matchDetails.json`: menit gol 32'/48'/90+4', lima kartu kuning (Marvin 7', Tuasalimony 64', Latuconsina 64', Fathur Yan 74', Rio Valentino 88'), delapan pergantian termasuk HT, dan 277 penonton. Timeline dan `LineupPitch` kini memuat semua kejadian; HT dicatat 46' agar urut sebelum gol 48'. Poster `hasil-persibangga.png` dan caption ikut memakai menit resmi.
- Beranda menampilkan dua hasil terakhir: kartu besar untuk laga terbaru dan kartu kecil untuk laga sebelumnya, keduanya tautan ke halaman detail. Jadi hasil Persipa 0-0 tidak hilang begitu matchday 2 selesai.
- Lineup laga 18 November masuk data situs dari e-start list panitia: XI dan cadangan PERSIBANGGA PURBALINGGA serta PERSIBO Bojonegoro, pelatih, dan perangkat laga di `src/data/seasons/2026-27/matchDetails.json`. Halaman `/pertandingan/2026-11-18-persibangga-purbalin-vs-persibo-bojonegoro` menampilkan keduanya sebelum kick-off, skor tetap kosong sampai laga selesai. Entri ditulis tangan, scrape detail berikutnya akan menggantikannya dengan data iLeague. Field `captain` di `MatchDetailPlayer` menandai ANGGER dan ILHAM IRHAZ sebagai badge C di `LineupPitch`; poster lineup memakai `Angger (C)`. Caption di `social/captions.md` nomor 10.
- Poster `lineup-persibangga.png` dari e-start list 18 November: XI 4-3-3 (A. Fernandi; Angger, Shevanton, Rio Valentino, Rangga; Marvin, M. Syahril, O. Chanigio; Romeo, Sehabudin, Putra Chaniago) + 10 pengganti sampai Jojo #76. Semua nomor punggung cocok dengan `players.json`, jadi foto tidak tertukar; pelatih I Putu Gede Swi Santoso.
- Poster hasil tandang Persibangga (`hasil-persibangga.png`, 18 November): 2-1 untuk tuan rumah, gol USAMA menit 32, SEHABUDIN menit 48, dan F. ARYA menit 90+4, badge KALAH. Mode `hasil` juga menerima field `babak` untuk poster skor sementara, dengan skor kosong tampil `-:-` abu-abu. Nama klub kini memangkas akhiran PURBALINGGA.
- Skuad 2026-27 di `players.json`: 29 pemain PERSIBO Bojonegoro disadur dari halaman klub iLeague (`/clubs/single/liga_nusantara_2026-27/PERSIBO_Bojonegoro`), menggantikan skuad arsip 2025-26 di halaman `/tim` dan `/pemain`. Foto dicerminkan dari `assets.ileague.id` ke `/img/players/` lewat `npm run fetch-assets` (28 dari 29; DIDIK. S belum punya foto di iLeague — URL-nya 404 — jadi `photo_url` dikosongkan agar tampil placeholder, bukan gambar rusak). Label & komentar usang "skuad 2025-26 / pendaftaran belum dibuka" di `/tim`, `/pemain`, `dataLoader`, dan `AGENT.md` diperbarui. Scraper `.scratch/scrape_ileague_2026_27_players.py` (parse → `npm run fetch-assets` → `--finalize`).
- Berita hasil uji coba terakhir: Persibo 1-1 PSN Ngada, 6 November 2026. Artikel `/tim/berita/persibo-ditahan-imbang-psn-ngada-1-1-uji-coba` memuat gol Wiraja menit 10, rekor pramusim 5-2-2 dari sembilan laga, konteks PSN Ngada sebagai pengganti Persekabpas, target promosi, dan laga pembuka 13 November. Gambar pakai poster hasil yang sudah ada (`/img/persibo-psn-ngada.png`), bukan foto laga lain.
- Poster hasil uji coba PSN Ngada (`hasil-psn-ngada.png`): skor 1-1, badge Seri, gol Wiraja menit 10. Laga 6 November di `friendlies.json` kini berisi skor dan pencetak gol, jadi beranda menampilkan kartu hasil dan tawaran tiket hilang. `FriendlyScorer.minute` opsional; blok skor mode `hasil` menyerap sisa ruang agar tidak ada pita kosong di atas CTA.
- Uji coba terjadwal: PERSIBO vs PSN Ngada, Jumat 6 November 2026, 15.30 WIB, Stadion Letjen H. Soedirman. Masuk `friendlies.json` dengan skor `null` (kini 1-1): kartu menampilkan jam kickoff, badge AKAN DATANG, dan tombol Beli tiket ke tiketbisa.com. Rekor menang/kalah hanya menghitung laga yang sudah selesai.
- `SportsEvent` JSON-LD di beranda untuk laga terjadwal terdekat. Laga terdekat yang belum dimainkan jadi event pertama yang dibaca crawler, kini 13 November. `startDate` ISO, venue + alamat Bojonegoro, homeTeam/awayTeam. `startDate` halaman pertandingan juga diperbaiki: `kickoff_iso` untuk 2026-27, tanggal ISO untuk arsip tanpa jam kickoff (sebelumnya string kosong). Harga tiket uji coba (Ekonomi Rp25.000, VIP Rp90.000) tampil di kartu dan dikirim sebagai dua `Offer`.
- Poster laga 1080×1350 untuk uji coba 6 November (`uji-coba-ps-ngada.png`): tipografi diperbesar (label 16–20px, nama tim 4.2rem, skor 9rem), ukuran yang sama dengan carousel jadwal grup. Field resep baru: `competition`, `tag`, `ticket`, `captions`. Harga tiket jadi satu baris di panel tanggal, bukan CTA — CTA oranye tetap `persibo.com`. Crest PSN Ngada dipetakan lewat alias `PSNGADA` di `dataLoader`, jadi "PSN Ngada" ikut memakai crest yang sama di situs.
- `npm run sosmed`: poster media sosial 1080×1080 dari halaman Astro `src/pages/sosmed/[poster].astro`, di-screenshot headless Chrome (`scripts/sosmed.mjs`) ke `social/out/`. Resep per gambar di `social/posts.json`; mode `jadwal` dan `hasil` (skor besar, badge MENANG/KALAH/SERI, pencetak gol dari field `scorers`), plus blok tiga laga berikutnya. Logo lawan pakai varian `/h/200/` agar tidak blur, footer poster bercap hak cipta.
- Carousel jadwal grup (4 slide 1080×1350): `src/pages/sosmed/jadwal/[bagian].astro`, dev-only lewat `getStaticPaths`. Cover memuat crest `/logo.png` (753×1024, bukan crest 160px yang blur kalau dibesarkan), indeks 14 tanggal, dan strip tujuh klub lawan; tiga slide sisanya satu bulan masing-masing. Tanggal dan jam dibaca dari `fixtures.json`, jadi tidak ada yang diketik tangan.
- `npm run derive-player-stats` (`scripts/derive-player-stats.js`): menurunkan statistik pemain dari `matchDetails.json` 2024-25 + 2025-26, bukan dari tabel iLeague. Penampilan = XI awal + pengganti yang benar-benar masuk (punya `substitution_minutes`), gol dan kartu dari linimasa. Jembatan nama pendek → lengkap ada di `scripts/player-alias.json`, dicocokkan lewat nomor punggung karena pencocokan nama samar gagal pada 12 dari 30 pemain. Skrip idempoten: boleh dijalankan ulang setelah data pertandingan bertambah.

- Tautan media sosial resmi di footer: Instagram, Threads, dan Facebook (`@persibocom`), ikon SVG sebaris dengan deskripsi situs, terbuka di tab baru. Daftarnya kini di `src/data/social.json` dan dirender lewat satu perulangan: menambah atau menonaktifkan tautan cukup mengubah data, bukan markup. Kalau daftarnya kosong, blok ikon tidak dirender sama sekali.
- Halaman `/arsip/sejarah`: prestasi (8 gelar, termasuk Juara Divisi Utama 2009-10, Juara Piala Indonesia 2012, dan promosi 2023-24) serta tiga musim lama dengan hasil pertandingan. Sumbernya RSSSF, diambil `.scratch/scrape_history_rsssf.py` → `src/data/history.json`.
  - 2009-10: 20 laga liga (12-1-7, 31-17, 37 poin) plus semifinal dan final yang dimenangkan lewat penalti 3-1 atas Deltras. Rekor dihitung ulang dari hasil pertandingan dan cocok persis dengan tabel RSSSF.
  - 2011-12 (Liga Prima Indonesia, peringkat 4) dan 2013 (didiskualifikasi) hanya menyimpan sebagian laga; halaman menyebut berapa yang bertahan, bukan menampilkannya seolah lengkap.
  - Musim sebelum 2024-25 tidak punya susunan pemain, pencetak gol, kartu, atau wasit di sumber mana pun, jadi halaman tidak merendernya sebagai kosong. Hanya skor yang ditampilkan.
  - iLeague tidak dipakai untuk ini: `/fixtures/index/PEGADAIAN_LIGA_2_2018` mengembalikan jadwal 2026, sehingga scrape per nama musim akan menulis jadwal tahun ini ke dalam file 2018.
  - Klasemen untuk 10 musim lama ditambahkan (2003 sampai 2013), 13 tabel dan 114 baris. Tabelnya dari RSSSF, ditampilkan per musim di atas daftar pertandingan: 2003 Divisi Satu Grup B, 2004 Divisi Dua tiga grup, 2005 Piala Indonesia dua wilayah, 2006 dan 2007 Divisi Satu, 2008-09 Liga Esia II, 2009-10 Divisi Utama Grup III, 2010-11 dan 2011-12 Liga Primer/Prima Indonesia, 2013 ISL. Musim yang dulu hanya punya rekor sekarang punya klasemen lengkap.
  - Catatan tiap klub di klasemen dibersihkan: RSSSF mengulang divisi tujuan di setiap baris ("Divisi Utama 2008"), yang dibuang; hanya "Qualified"/"Relegated" dan pengurangan poin yang disimpan.
  - Alamat email penulis RSSSF dibuang dari baris kredit; yang ditampilkan hanya nama, sesuai syarat atribusi.
  - Kolom klasemen mengikuti komponen klasemen yang sudah ada: di ponsel hanya #, Klub, Main, Poin; M/S/K/Gol muncul mulai layar kecil ke atas. Tidak ada geser horizontal.
  - Teks halaman ditulis sebagai penyajian data, bukan laporan riset: paragraf metodologi tiga bagian diganti satu baris, catatan per musim dipendekkan, dan kredit penulis jadi satu baris tanpa menjelaskan syarat lisensinya di UI.
  - Penamaan musim dijelaskan di halaman: "2009-10" berarti kompetisi dua tahun yang mulai pertengahan tahun, "2013" berarti satu tahun kalender yang mulai awal tahun. Tiap musim juga menyebut jendela waktunya sendiri, karena periode 2011-2014 terganggu dualisme federasi dan sanksi.
  - Kredit penulis RSSSF diambil dari footer dokumen dan ditampilkan per musim (Feri Istanto, Novan Herfiyana, Karel Stokkermans untuk 2009-10; Karel Stokkermans untuk 2011-12 dan 2013), sesuai syarat RSSSF yang mewajibkan pencantuman penulis.

### Fixed
- Kartu "Pertandingan terakhir" di beranda kini bisa diklik ke halaman detail laga. `LastMatchCard` merender elemen `<a>` saat prop `href` diisi, dengan border hover seperti kartu jadwal; kartu laga uji coba tidak berubah karena tidak diberi `href`.
- Laga kandang-tandang PERSIBANGGA (18 November 2026) semula tercatat 17 November di `src/data/seasons/2026-27/fixtures.json`. Halaman jadwal iLeague (`/fixtures/index/LIGA_NUSANTARA_2026-27/2`) dan halaman detailnya sama-sama menyebut Rabu, 18 November; `kickoff_iso` dan `match_url` ikut dikoreksi.
- Carousel sempat menyebut "putaran 1" untuk 14 laga. Yang benar: 14 laga itu seluruh fase grup Grup B (8 klub, kandang-tandang), jadi labelnya "Jadwal Grup".
- Statistik pemain salah di sumbernya: kolom "Penampilan" iLeague menghitung pemain yang masuk daftar pertandingan, bukan yang bermain — totalnya 21 per laga, jadi kiper cadangan terbaca 12 dan SAMSUL terbaca 79 main. Sekarang IKHSAN 3, SAMSUL 9, OSCAR 12, BAYU NUGROHO 11.
- Baris `club_history` bertahun `"20225"` (salah ketik iLeague) dikoreksi jadi `2025`, sehingga musim 2025-26 akhirnya muncul di grafik "Statistik Per Musim".
- "Total Karir", grafik per musim, dan daftar Top Scorer/Most Appearances tidak lagi menjumlah baris hasil scrape; hanya baris yang diturunkan dari match details (`source: derived:matchDetails`).
- Saves tidak lagi tampil `0` untuk kiper: tidak ada sumber yang menerbitkannya di Liga Nusantara, jadi profil menampilkan `—` dengan catatan "tidak dilacak" dan kolom Saves di tabel pemain disembunyikan selama seluruh skuad tidak punya angkanya.
- Kolom posisi di indeks pencarian kosong untuk 30 pemain karena `players.json` menyimpan `position: ""`; sekarang memakai `playerDetails.json`.
- Pencocokan alias sempat peka huruf besar-kecil, jadi ILHAM, JOVAN, FAHMI, dan YOGA PRASETYA terbaca 0 penampilan padahal kartunya tercatat dari laga yang sama. Sekarang semua perbandingan lewat kunci ternormalisasi.
- Riwayat klub menyimpan baris kembar dari iLeague sendiri (ADRE ARIDO mencantumkan musim U20 yang sama tujuh kali); 8 baris kembar dibuang agar penjumlahan tidak menggelembung.
- Penimpaan angka hanya menyasar baris berklub PERSIBO pada tahun yang bersangkutan, bukan baris klub lain: 2024-25 tercatat dengan dua label kompetisi (`PEGADAIAN LIGA 2` dan `PNM LIGA NUSANTARA`), dan pemain seperti SAMSUL/JOKO S/ILHAM menghabiskan musim itu di klub lain sehingga angkanya tidak boleh disentuh.

- `npm run derive-player-stats` kini juga mengisi `statistics` pemain yang musim terakhirnya 2024-25 (sebelumnya semua 0 karena rumusnya mengunci 2025-26), dan memilih musim terbaru **di PERSIBO**, bukan musim terbaru di klub mana pun.

- Halaman `/arsip/pemain/` hanya memakai sepertiga lebar desktop: tabelnya dikurung `max-w-3xl` (766px dari 1440px). Sekarang penuh, nama 12px → 15px, tinggi baris 49px → 65px, foto 32px → 40px.
- 35 dari 64 baris arsip tidak bisa diklik karena tidak punya halaman. iLeague masih menyajikan profil 2024-25 (`.scratch/scrape_ileague_2024_25_players.py`), jadi 29 pemain mendapat profil lengkap dengan riwayat karier. Tujuh sisanya tidak punya halaman sama sekali di iLeague (semua varian URL dialihkan ke daftar klub), jadi dipulihkan dari detail pertandingan (`.scratch/backfill_matchday_players.py`): nomor punggung, posisi, dan menit bermain. Ke-64 baris kini tertaut, nol 404.
- `normalizeHistory` menyimpan baris pertama saat menduplikasi dan membuang baris hasil hitung ulang, sehingga semua angka turunan tidak pernah sampai ke halaman. Baris derived sekarang menang.
- Statistik utama pemain arsip mengambil musim di klub lain: GERRI terbaca 8 main untuk PERSIBO padahal itu 8 laga bersama Sriwijaya FC. Sekarang dibatasi ke baris berklub PERSIBO.
- Label "Skuad 2025-26" di header profil kini mengikuti musim terakhir pemain di PERSIBO.
- Saves tidak lagi ditampilkan dari baris yang penampilannya sudah dikoreksi: angka scrape (GERRI 33 saves) berpasangan dengan 21 penampilan yang salah. ILeague memang menerbitkan saves untuk kompetisi lama, jadi angka itu tetap dipakai bila barisnya utuh.
- Indeks pencarian hanya memuat 30 pemain skuad walau arsipnya 64 orang; sekarang seluruh profil ikut, sehingga nama seperti GERRI MARTIN MILLIAN MANDAGI bisa ditemukan.
- Posisi dan musim di tabel menempel tanpa spasi di mobile ("P. GAWANG2025-26") karena keduanya sebaris flex; sekarang bertumpuk.

### Changed
- Klasemen Liga Nusantara 2026-27 diperbarui dari iLeague setelah matchday 2 (18 November). Persibangga naik ke posisi 3 Grup B lewat kemenangan 2-1; Persibo turun ke posisi 7 dengan 1 poin dari dua laga. `fixtures.json` menandai laga selesai, `matchDetails.json` mencatat tiga gol: USAMA 32', SEHABUDIN 48', F. ARYA 90+4' (dari match report resmi). Scraper `.scratch/scrape_ileague.py` kini mempertahankan jam kick-off laga selesai yang sebelumnya hilang saat scrape berikutnya.
- `/live` memutar PERSIBANGGA Purbalingga vs PERSIBO Bojonegoro (Liga Nusantara 2026/27), video `UOjP1O_0qHc`. Judul, embed, tautan YouTube, dan gambar OG ikut memakai id baru.
- Portrait ofisial diganti versi terbaru iLeague. Halaman klub menunjuk path `official/101/29/`, yang berisi foto musim 2026-27 (jersey putih/ungu); path lama `official/OF...` masih menyimpan foto musim sebelumnya. File di `assets.ileague.id` untuk path baru balas 404, jadi `officials.json` memakai URL `liasfiles.ileague.id:8443` yang benar-benar melayani gambarnya (ekstensi `.jpg`). Delapan portrait dicerminkan ulang ke `public/img/officials/`.
- Ofisial 2026-27 diperbarui dari iLeague: 8 orang (sebelumnya 3). Tambahan pelatih kiper, analis, dokter tim, dan fotografer; Rian Ikrawansyah tetap sekretaris, Tisna Wijaya kini berbagi posisi masseur dengan Dio Kevin Alief Utama. Semua portrait dicerminkan ke `public/img/officials/` dan tercatat di `assets-manifest.json`. `fetch-assets` menandai foto ofisial sebagai musim 2026-27 (sebelumnya hardcode 2025-26).
- Arsip 2025-26 dilengkapi: 12 dari 12 pertandingan punya detail (sebelumnya 3), masing-masing dengan XI + cadangan + pelatih kedua tim, daftar gol/kartu, wasit lengkap (termasuk asisten 2 dan cadangan wasit), dan venue. Scraper-nya `.scratch/scrape_ileague_2025_26.py`, memakai parser 2024-25 ditambah pembaca blok hero untuk gol/kartu karena tab Linimasa 2025-26 kosong di sumber. Statistik pertandingan tidak diisi: iLeague tidak pernah menerbitkannya untuk musim ini.
- Seluruh halaman memakai satu bahasa desain "broadcast" dari homepage: judul `font-cond` uppercase, panel kotak `bg-[#0c0b0f]` + `border-white/12`, aksen oranye, tanpa sudut membulat.
- `PageHeader.astro` baru sebagai header halaman bersama (label, judul, meta, deskripsi).
- `StandingsTable`, `MatchCard`, `PlayerCard`, `Lineup`, `FilterBar`, `SearchBar`, `Breadcrumb`, `ShareButtons`, `TopPerformers`, `PlayerStatsChart` dirombak mengikuti token tersebut.
- Halaman pertandingan tidak lagi memakai tab Hasil/Jadwal: kedua bagian ditampilkan berurutan.
- Daftar berita kini data-driven (array `articles`), bukan markup duplikat per artikel.
- Profil tim disusun ulang: grid dua kolom, panel prestasi di sidebar, FAQ memakai data yang sama dengan JSON-LD.

### Removed
- `MatchTimelineCard.astro` (tidak dipakai halaman mana pun).
- Filter pemain duplikat: satu panel filter dipakai untuk mobile dan desktop.

## [1.0.0] - 2025-12-05

### Added

#### Fitur Utama
- ✅ Setup proyek Astro dari scratch dengan Tailwind CSS dan TypeScript
- ✅ Integrasi data dari JSON files (players, officials, fixtures, standings, teams)
- ✅ Halaman homepage dengan hero section, timeline pertandingan, klasemen, top scorer, dan berita terbaru
- ✅ Halaman daftar pemain dengan search dan filter (posisi, usia, negara)
- ✅ Halaman detail pemain dengan informasi lengkap (foto, statistik, riwayat klub)
- ✅ Halaman jadwal & hasil pertandingan dengan tab switcher
- ✅ Halaman detail pertandingan dengan lineup, events timeline, dan statistik
- ✅ Halaman tim (profil, official, berita, galeri)
- ✅ Dynamic routes untuk pemain (`/pemain/[slug]`) dan pertandingan (`/pertandingan/[slug]`)

#### Komponen
- ✅ `Breadcrumb.astro` - Navigasi breadcrumb dengan JSON-LD schema
- ✅ `Lineup.astro` - Komponen untuk menampilkan lineup pertandingan
- ✅ `MatchCard.astro` - Card untuk menampilkan pertandingan
- ✅ `MatchTimelineCard.astro` - Card untuk timeline pertandingan di homepage
- ✅ `PlayerCard.astro` - Card untuk menampilkan pemain
- ✅ `StandingsTable.astro` - Tabel klasemen yang responsive

#### SEO & Analytics
- ✅ SEO Meta Tags lengkap (keywords, author, robots, language, revisit-after)
- ✅ Open Graph dan Twitter Card meta tags
- ✅ Canonical URL
- ✅ Structured Data (JSON-LD) untuk:
  - Organization
  - SportsTeam
  - Person (pemain)
  - NewsArticle
  - SportsEvent
  - FAQPage
  - BreadcrumbList
- ✅ Sitemap otomatis dengan `@astrojs/sitemap`
- ✅ Google Analytics (gtag.js) dengan ID `G-W843MTD8G4`
- ✅ Google AdSense integration

#### UI/UX
- ✅ Mobile-first responsive design
- ✅ Dark theme dengan Tailwind CSS
- ✅ Bottom navigation untuk navigasi mudah
- ✅ Scroll to top button
- ✅ Collapsible filters untuk pemain
- ✅ Tab switcher untuk jadwal/hasil pertandingan
- ✅ Quick jump links untuk klasemen grup
- ✅ Horizontal scroll untuk top players section
- ✅ Responsive tables untuk klasemen
- ✅ Intro text sections di berbagai halaman untuk SEO

#### Konten
- ✅ Artikel berita:
  - "Siap Tempur di Solo! Persibo Bojonegoro Resmi Luncurkan Skuad dan Jersey Anyar Musim 2025/2026"
  - "Pukulan Telak di Injury Time, Persibo Tumbang 0-1 dari RANS Nusantara FC di Laga Perdana"
  - "Bangkit Persibo Raih Kemenangan Perdana Tumbangkan Persikutim"
  - "Drama Penalti Degradasi Liga 2"
- ✅ Profil tim dengan FAQ section
- ✅ Credit "Jengker Proudly Present Persibo v2"
- ✅ Disclaimer "Unofficial" di halaman tim

#### Data Integration
- ✅ Loader functions untuk semua data types (`dataLoader.ts`)
- ✅ TypeScript types untuk semua data structures (`types.ts`)
- ✅ Support untuk match details (lineup, events, statistics)
- ✅ Support untuk player details dengan foto
- ✅ Support untuk team logos

### Changed

#### Homepage
- ✅ Hero section: Ganti background dengan `hero.jpg`, hapus logo dari tengah
- ✅ Intro text: Pindahkan dari atas ke bawah hero card
- ✅ Timeline pertandingan: 
  - Hapus badge menang/kalah/seri
  - Urutkan: pertandingan selanjutnya → hasil pertandingan terakhir
  - Layout vertikal (tim atas-bawah)
- ✅ Top Players: Horizontal scroll, sort berdasarkan club history terbanyak
- ✅ Berita Terbaru: Awalnya horizontal scroll, kemudian diubah ke single article full width

#### Halaman Pemain
- ✅ Ukuran foto pemain: Ditingkatkan untuk menampilkan kepala dan bagian bawah
- ✅ Filter & Search: Perbaikan JavaScript untuk menghindari syntax error

#### Halaman Pertandingan
- ✅ Match detail header: Responsive design untuk mobile
- ✅ Link detail: Internal link ke halaman detail pertandingan untuk match selesai

#### Klasemen
- ✅ Tabel klasemen: Refactor dari CSS grid ke HTML table dengan fixed column widths untuk alignment yang lebih baik

#### Layout
- ✅ Header: Ganti "Beranda Tim" menjadi "PERSIBO Bojonegoro" dengan logo
- ✅ Header notification button: Awalnya diubah ke dropdown menu, kemudian dihapus karena redundant dengan bottom navigation
- ✅ Footer: Tambahkan disclaimer "Unofficial" dengan styling elegan

### Fixed

- ✅ `GetStaticPathsRequired` error: Implementasi `getStaticPaths()` untuk semua dynamic routes
- ✅ JSON import issues: Perbaikan pattern import untuk JSON files
- ✅ Player detail pages not found: Enhanced `getStaticPaths()` untuk memastikan semua pemain memiliki halaman detail
- ✅ Fixtures JSON loading error: Re-format JSON dengan consistent indentation
- ✅ `@astrojs/sitemap` module not found: Install package dan update `package.json`
- ✅ Client-side JavaScript errors: Perbaikan TypeScript syntax di client-side scripts
- ✅ Match detail page generation error: Perbaikan variable reference (`f` → `fixture`)
- ✅ Sitemap generation: Troubleshooting dan verifikasi sitemap files di `dist` folder

### Technical Details

#### Dependencies
```json
{
  "dependencies": {
    "astro": "^4.15.0"
  },
  "devDependencies": {
    "@astrojs/sitemap": "^3.2.0",
    "@astrojs/tailwind": "^5.1.3",
    "tailwindcss": "^3.4.1"
  }
}
```

#### Configuration
- Site URL: `https://persibo.com`
- Sitemap: Enabled dengan default settings
- Tailwind: Dark mode enabled

#### Data Files
- `players.json` - Daftar pemain
- `playerDetails.json` - Detail pemain dengan foto
- `officials.json` - Official & staff dengan foto
- `fixtures.json` - Jadwal & hasil pertandingan
- `matchDetails.json` - Detail pertandingan (lineup, events, stats)
- `standings.json` - Klasemen Liga Nusantara 2025-26 Grup C
- `teams.json` - Informasi tim dengan logo

---

## [1.0.1] - 2025-12-05

### Fixed

#### SEO & Schema Improvements
- ✅ **Organization Schema**: Menambahkan `streetAddress` ("JL. UNTUNG SUROPATI NO. 39") dan `postalCode` ("62115") ke schema Organization di `Layout.astro` dan `tim/profil.astro`
- ✅ **NewsArticle Schema**: Memperbaiki format `datePublished` dan `dateModified` dari format tanggal (`2025-12-04`) ke format ISO 8601 dengan timezone (`2025-12-04T00:00:00+07:00`) untuk validitas schema.org
- ✅ **NewsArticle Author**: Menambahkan property `url` ke schema Organization author untuk semua artikel berita
- ✅ **Artikel berita yang diperbaiki**:
  - `bangkit-persibo-raih-kemenangan-perdana-tumbangkan-persikutim.astro`
  - `siap-tempur-solo-launching-skuad-jersey-2025.astro`
  - `pukulan-telak-injury-time-persibo-tumbang-rans.astro`
  - `drama-penalti-degradasi-liga-2.astro`

#### UI/UX Fixes
- ✅ **Halaman Pertandingan (Production)**: Memperbaiki masalah link jadwal yang tidak bisa diklik di production dengan:
  - Menambahkan `is:inline` pada script tab switcher untuk memastikan script berjalan di production
  - Menggunakan IIFE (Immediately Invoked Function Expression) untuk menghindari konflik scope
  - Menambahkan `pointer-events: auto` dan `z-index` pada `MatchCard` component untuk memastikan link dapat diklik
  - Menambahkan `cursor-pointer` dan `relative z-10` pada semua link di `MatchCard`

---

## [1.0.2] - 2025-12-06

### Added

#### Desktop Design Enhancements
- ✅ **Desktop Top Navigation**: Menambahkan top navigation bar untuk desktop dengan menu horizontal (Beranda, Jadwal, Klasemen, Pemain, Tim)
- ✅ **Hybrid Navigation**: Top nav untuk desktop, bottom nav untuk mobile
- ✅ **Desktop Header**: Menambahkan header dengan page title untuk desktop
- ✅ **Footer Desktop**: Menambahkan footer dengan credit "Jengker Proudly Present Persibo v2" dan disclaimer "Website Unofficial"
- ✅ **Container Max-Width**: Semua halaman utama menggunakan `max-w-7xl mx-auto` untuk konsistensi layout desktop

#### Layout Improvements
- ✅ **Homepage Desktop**: 
  - Grid layout 3 kolom (2 kolom konten utama + 1 kolom sidebar)
  - Timeline pertandingan: Grid 2-3 kolom di desktop
  - Top Players: Grid 2-4 kolom di desktop
  - Berita Terbaru: Grid 3 kolom di desktop, horizontal scroll di mobile
- ✅ **Halaman Pertandingan Desktop**: Grid 2 kolom untuk match cards
- ✅ **Halaman Klasemen Desktop**: Optimasi spacing dan font sizes untuk desktop
- ✅ **Halaman Tim Desktop**: 
  - Grid 2 kolom untuk menu tim
  - Grid 3 kolom untuk official/staff
  - Grid 2 kolom untuk berita list
- ✅ **Detail Pertandingan Desktop**: Optimasi layout lineups dan statistics

### Changed

#### Player Detail Page
- ✅ **Layout Desktop**: Restrukturisasi layout menjadi foto di kiri (350px fixed width, sticky) dan semua info di kanan dalam satu kolom
- ✅ **Foto Portrait**: Perbaikan aspect ratio (`aspect-[3/4]` mobile, `aspect-[2/3]` desktop) dengan `max-w-sm lg:max-w-md` dan `object-center` untuk foto portrait yang lebih optimal
- ✅ **Stats Grid**: Grid 2x2 di mobile, 4 kolom di desktop
- ✅ **Mobile Layout**: Foto tetap di atas untuk mobile-first approach

#### Homepage
- ✅ **Berita Terbaru**: 
  - Tampilkan 3 artikel (sebelumnya hanya 1)
  - Mobile: Horizontal scroll dengan `overflow-x-auto`
  - Desktop: Grid 3 kolom
- ✅ **Top Players**: Filter hanya menampilkan pemain dengan umur > 28 tahun

#### Components
- ✅ **MatchCard**: Optimasi spacing dan hover effects untuk desktop
- ✅ **PlayerCard**: Optimasi spacing dan hover effects untuk desktop dengan scale transform
- ✅ **StandingsTable**: Perbaikan column widths dan spacing untuk desktop

### Technical Details

#### Breakpoints
- Mobile: default (< 640px)
- Tablet: `md:` (≥ 768px)
- Desktop: `lg:` (≥ 1024px)
- Large Desktop: `xl:` (≥ 1280px)

#### CSS Grid Layouts
- Homepage: `lg:grid lg:grid-cols-3` untuk main content area
- Match Cards: `lg:grid lg:grid-cols-2`
- Player Cards: `lg:grid lg:grid-cols-2 xl:grid-cols-3` atau `lg:grid-cols-4`
- News Articles: `lg:grid lg:grid-cols-2` atau `lg:grid-cols-3`
- Player Detail: `lg:grid lg:grid-cols-[350px_1fr]` (foto fixed width + flexible content)

---

## [1.0.4] - 2025-12-06

### Changed

#### SEO Optimization
- ✅ **Konsistensi Penulisan Tahun**: Mengubah semua instance "2025-26" dan "2025/2026" menjadi "2025-2026" (format lengkap) untuk optimasi SEO yang lebih baik
  - Meta descriptions (semua halaman)
  - Page titles
  - Headings (H1, H2)
  - Konten artikel dan preview
  - Alt text gambar
  - Schema markup (JSON-LD)
  - Keywords meta tag
- ✅ **Manfaat SEO**: Format lengkap "2025-2026" lebih eksplisit, deskriptif, dan optimal untuk long-tail keywords

#### Homepage Image Optimization
- ✅ **Gambar Berita & Hero**: Menambahkan atribut optimasi (`decoding="async"`, width/height eksplisit) untuk semua gambar di homepage
  - Hero image: `1600x900` dengan `decoding="async"`
  - Gambar berita artikel: `1200x600` dengan `decoding="async"`
  - Sakpole image: `1600` width dengan `decoding="async"`

#### Player List Page
- ✅ **Grid Layout**: 
  - Mobile: 1 kolom
  - Tablet: 2 kolom
  - Desktop: 3 kolom (dengan sidebar filter)
  - Menghapus `xl:grid-cols-4` untuk konsistensi 3 kolom di semua ukuran desktop
- ✅ **Nama Pemain**: Perbaikan truncate menjadi `line-clamp-2` agar nama panjang tidak terpotong seperti "ikhs..." dan bisa wrap ke 2 baris dengan `leading-tight`

### Fixed

- ✅ **Build Errors**: Perbaikan missing imports untuk `optimizeTeamLogo` dan `optimizePlayerPhoto` di beberapa halaman

---

## [1.0.3] - 2025-12-06

### Added

#### Image Optimization
- ✅ **Weserv.nl Integration**: Implementasi optimasi gambar eksternal menggunakan weserv.nl proxy untuk gambar dari ileague.id dan ligaindonesiabaru.com
- ✅ **Utility Functions**: 
  - `optimizeImage()` - Fungsi utama untuk optimasi gambar eksternal dengan WebP conversion
  - `optimizePlayerPhoto()` - Optimasi foto pemain (small/medium/large sizes)
  - `optimizeTeamLogo()` - Optimasi logo tim dengan retina display support (2x resolution)
- ✅ **Auto Format Detection**: WebP conversion otomatis untuk browser yang support
- ✅ **Smart Cropping**: Enable smart crop untuk foto pemain portrait

### Changed

#### Player Detail Page
- ✅ **Layout Desktop**: Restrukturisasi layout menjadi foto portrait di kiri (350px fixed width, sticky) dan semua info di kanan dalam satu kolom
- ✅ **Foto Portrait**: Perbaikan aspect ratio dan positioning (`aspect-[3/4]` mobile, `aspect-[2/3]` desktop) dengan `object-center` untuk foto portrait yang lebih optimal
- ✅ **Foto Mobile**: Tetap di atas dengan layout centered untuk mobile-first approach

#### Player List Page
- ✅ **Grid Layout**: 
  - Mobile: 1 kolom
  - Tablet: 2 kolom
  - Desktop: 3 kolom (dengan sidebar filter)
- ✅ **Nama Pemain**: Perbaikan truncate menjadi `line-clamp-2` agar nama panjang tidak terpotong seperti "ikhs..." dan bisa wrap ke 2 baris

#### Homepage
- ✅ **Berita Terbaru**: 
  - Tampilkan 3 artikel (sebelumnya hanya 1-2)
  - Mobile: Horizontal scroll dengan `overflow-x-auto`
  - Desktop: Grid 3 kolom
- ✅ **Top Players**: Filter hanya menampilkan pemain dengan umur > 28 tahun

#### Layout & Navigation
- ✅ **Desktop Header**: Menghapus header desktop yang redundan (karena sudah ada top navigation bar)
- ✅ **Halaman Berita**: 
  - Perbaikan layout header (back button hidden di desktop)
  - Perbaikan positioning artikel dengan `relative` positioning untuk judul yang benar
- ✅ **Footer Desktop**: Desain footer baru dengan:
  - Grid 4 kolom (Logo & Brand, Navigasi, Informasi, Tautan)
  - Credit "Jengker Proudly Present Persibo v2"
  - Disclaimer badge dan text

#### Components
- ✅ **PlayerCard**: 
  - Nama menggunakan `line-clamp-2` untuk wrap 2 baris
  - Optimasi gambar eksternal dengan weserv.nl
- ✅ **Lineup**: 
  - Filter validasi player yang lebih ketat untuk menghapus data tidak valid:
    - Name harus mengandung minimal 1 huruf
    - Tidak boleh hanya angka/spaces
    - Tidak boleh dimulai dengan angka
    - Panjang name 3-50 karakter
    - Jersey number 1-99
- ✅ **MatchCard**: Optimasi logo tim eksternal dengan weserv.nl
- ✅ **StandingsTable**: Optimasi logo tim eksternal dengan weserv.nl
- ✅ **MatchTimelineCard**: Optimasi logo tim eksternal dengan weserv.nl
- ✅ **Official Cards**: Optimasi foto official eksternal dengan weserv.nl

### Fixed

#### Build Errors
- ✅ **Missing Imports**: Menambahkan import `optimizeTeamLogo` dan `optimizePlayerPhoto` yang hilang di beberapa halaman
  - `pertandingan/[slug].astro` - Import optimizeTeamLogo
  - `tim/official.astro` - Import optimizePlayerPhoto

#### Data Validation
- ✅ **Lineup Data**: Filter yang lebih ketat untuk menghapus entry dengan name tidak valid (angka panjang, gabungan banyak nama tanpa separator)

### Technical Details

#### Image Optimization Strategy
- **Local Images**: Tetap menggunakan Astro Image Optimization (sharp) untuk gambar lokal
- **External Images**: Otomatis dioptimasi via weserv.nl dengan:
  - WebP format conversion
  - Quality: 85% untuk foto, 90% untuk logo
  - Smart cropping enabled
  - Retina-ready (2x resolution untuk logo)
  - Auto format detection (WebP when supported)

#### Grid Layouts Updated
- Player List: `grid-cols-1 md:grid-cols-2 lg:grid-cols-3`
- Official List: `grid-cols-1 md:grid-cols-2 lg:grid-cols-3`
- News Articles: `grid-cols-1 lg:grid-cols-3` (homepage), `grid-cols-1 lg:grid-cols-2` (berita page)

---

## [1.0.6] - 2025-01-06

### Added

#### Share Buttons
- ✅ **Native Web Share API**: Support untuk mobile devices dengan fallback ke custom buttons
- ✅ **Custom Share Buttons**: WhatsApp, Facebook, Twitter/X, Telegram, dan Copy Link untuk desktop
- ✅ **Visual Feedback**: Toast notification saat link berhasil di-copy
- ✅ **Komponen ShareButtons.astro**: Reusable component untuk semua halaman
- ✅ **Integrated**: Di halaman player detail, match detail, dan news articles

#### Pencarian Global (Global Search)
- ✅ **Search Bar**: Integrated di header desktop dan mobile
- ✅ **Cross-page Search**: Mencari players, news, matches, dan teams
- ✅ **Autocomplete**: Dropdown results dengan kategori
- ✅ **Search Results**: 
  - Grouped by category (Pemain, Berita, Pertandingan, Tim)
  - Highlight search terms
  - Thumbnail images untuk setiap result
  - Link ke halaman detail
- ✅ **Search Index Generation**: Script `scripts/generate-search-index.js` untuk generate index dari semua data
- ✅ **Performance**: 
  - Debounced search (300ms delay)
  - Shared search index untuk multiple instances
  - Client-side fuzzy search algorithm

#### Components
- ✅ **GlobalSearch.astro**: Komponen baru untuk global search dengan support multiple instances
- ✅ **Layout.astro**: Integrated GlobalSearch di desktop dan mobile header

### Technical

- ✅ **Multiple Search Instances**: Support untuk desktop dan mobile dengan unique IDs menggunakan data attributes
- ✅ **Shared State**: Search index menggunakan window object untuk menghindari duplicate declarations
- ✅ **Search Index**: Disimpan di `/public/search-index.json` yang di-generate saat build
- ✅ **Data Attributes**: Menggunakan data attributes instead of IDs untuk menghindari conflicts

## [1.0.5] - 2025-12-06

### Added

#### Statistik Pemain Lebih Detail
- ✅ **Grafik Statistik Per Musim**: 
  - Line chart interaktif menampilkan perkembangan statistik pemain per tahun
  - Dataset: Main, Gol, dan Saves (untuk kiper)
  - Theme gelap yang konsisten dengan design system
  - Interactive tooltips dengan informasi lengkap
  - Menggunakan Chart.js 4.4.0 via CDN (UMD build)
- ✅ **Total Karir**: 
  - Perhitungan total statistik dari semua musim (club_history)
  - Menampilkan: Total Main, Total Gol, Total Saves (kiper), Total Kartu Kuning, Total Kartu Merah
  - Layout grid responsif
- ✅ **Statistik Lebih Lengkap**:
  - Rata-rata gol per main
  - Rata-rata saves per main (untuk kiper)
  - Total karir vs statistik musim saat ini
  - Breakdown kartu (kuning dan merah)
- ✅ **Perbandingan dengan Pemain Lain**:
  - Top Scorer: Top 5 pemain berdasarkan total gol
  - Most Appearances: Top 5 pemain berdasarkan total main
  - Top Goalkeeper: Top 5 kiper berdasarkan total saves
  - Progress bar visualisasi perbandingan
  - Highlight pemain saat ini dengan badge peringkat
  - Link ke profil pemain lain untuk perbandingan

#### Components
- ✅ **PlayerStatsChart.astro**: Komponen baru untuk visualisasi grafik statistik per musim
- ✅ **TopPerformers.astro**: Komponen baru untuk perbandingan statistik dengan pemain lain
- ✅ **PlayerDetail.astro**: Enhanced dengan:
  - Statistik tambahan (assists, saves untuk kiper, breakdown kartu)
  - Integrasi chart statistik per musim
  - Integrasi top performers comparison
  - Penyesuaian otomatis untuk kiper (menampilkan saves bukan assist)

### Changed

#### Player Detail Page
- ✅ **Stats Cards**: 
  - Statistik utama (Main, Gol, Assist/Saves, Kartu) dengan total karir di bawah
  - Row tambahan untuk statistik rata-rata dan total karir
  - Penyesuaian warna untuk highlight (primary, accent-teal, yellow, red)
- ✅ **Club History**: 
  - Menampilkan saves untuk kiper di setiap musim
  - Layout yang lebih informatif

#### Data Processing
- ✅ **Chart Data Parsing**:
  - Filter dan validasi tahun (2010-2030)
  - Perbaikan typo "20225" menjadi "2025"
  - Sorting berdasarkan tahun (terlama ke terbaru)
  - Handling data kosong atau tidak valid

### Fixed

#### Chart.js Integration
- ✅ **Chart Loading**: Menggunakan UMD build Chart.js via script tag untuk kompatibilitas lebih baik
- ✅ **Script Execution**: Perbaikan timing untuk memastikan canvas sudah ter-render sebelum chart initialization
- ✅ **Error Handling**: Penanganan error yang lebih baik untuk loading Chart.js dan parsing data

### Technical Details

#### Chart Implementation
- **Library**: Chart.js 4.4.0 via CDN (UMD build)
- **Loading Strategy**: Lazy load via script tag dengan check untuk avoid double loading
- **Data Storage**: Menggunakan data attributes pada canvas element untuk pass data ke client script
- **Initialization**: DOMContentLoaded + delay untuk memastikan komponen sudah ter-render
- **Chart Type**: Line chart dengan multiple datasets
- **Styling**: Custom dark theme yang konsisten dengan design system

#### Performance
- Chart.js di-load hanya saat diperlukan (lazy loading)
- Script execution dengan proper timing untuk avoid blocking
- Error handling untuk graceful degradation jika Chart.js gagal load

---

## [1.0.7] - 2025-12-08

### Added

#### Konten
- ✅ **Artikel Berita Baru**: "Persibo Bojonegoro Lawan Persika Karanganyar Jumat 12 Desember" - Preview pertandingan Liga 3 Nusantara 2025-2026

#### Performance Optimization
- ✅ **Google Tag Manager Optimization**: Load on user interaction (click, scroll, touch, keydown) untuk mengurangi unused JavaScript (~55.4 KiB savings)
- ✅ **Chart.js Lazy Loading**: Menggunakan Intersection Observer untuk load Chart.js hanya saat chart terlihat di viewport
- ✅ **CSS Optimization**: 
  - `cssCodeSplit: false` untuk mengurangi dependency chain
  - `manualChunks: undefined` untuk mencegah chunk splitting yang tidak perlu
- ✅ **Rocket Loader Prevention**: 
  - Meta tags untuk disable Cloudflare Rocket Loader
  - Script prevention untuk mencegah Rocket Loader memblokir rendering
  - `data-cfasync="false"` pada AdSense script
- ✅ **Resource Hints**: DNS prefetch untuk cdn.jsdelivr.net (Chart.js CDN)

### Changed

#### Homepage
- ✅ **Berita Terbaru**: Menampilkan 3 artikel terbaru (artikel baru ditambahkan di posisi pertama)

#### Player Detail Page
- ✅ **TopPerformers Component**: Mengganti `full_name` menjadi `name` untuk menampilkan nama pemain yang benar

#### Player List Page
- ✅ **Script Structure**: Perbaikan indentasi dan struktur function untuk menghindari syntax error

### Fixed

- ✅ **TopPerformers Data**: Perbaikan tampilan nama pemain yang sebelumnya menampilkan data salah
- ✅ **Player List Script**: Perbaikan syntax error di `pemain/index.astro` dengan struktur function yang benar
- ✅ **Search & Filter**: Perbaikan script dengan `is:inline` untuk memastikan berfungsi di production

### Technical Details

#### Performance Improvements
- **GTM Loading Strategy**: Load setelah user interaction atau fallback 5 detik untuk memastikan analytics tetap berfungsi
- **Chart.js Loading**: Intersection Observer dengan `rootMargin: '50px'` untuk preload sebelum chart terlihat
- **CSS Build**: Single CSS bundle untuk mengurangi network dependency chain
- **Rocket Loader**: Multiple prevention methods untuk memastikan tidak memblokir rendering

---

## [Unreleased]

### Planned
- [ ] Galeri foto/video
- [ ] Grafik statistik pertandingan
- [ ] Print-friendly styles
- [ ] PWA support
- [ ] Multi-language support (jika diperlukan)

---

**Catatan**: Semua perubahan mengikuti prinsip mobile-first design dan SEO best practices.
