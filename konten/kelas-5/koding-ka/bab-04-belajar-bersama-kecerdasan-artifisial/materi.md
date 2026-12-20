# Bab 04: Belajar Bersama Kecerdasan Artifisial: Si Cerdas yang Terus Belajar

Kelas 5 · Fase C · Koding dan Kecerdasan Artifisial · Elemen: Pemanfaatan dan Pengembangan Kecerdasan Artifisial
Status: review-guru

**Prasyarat bab:** kka-5-3 Kecerdasan Artifisial: Teman Baru di Dunia Digital (Buku Guru hlm. 178: anak sudah mengenal konsep KA secara umum dari bab sebelumnya, termasuk bahwa KA belajar dari data dan membuat keputusan dari pola yang dikenali). Buku Guru juga menyebut kebiasaan membedakan benda menurut warna, bentuk, ukuran, atau fungsi (bekal dari IPAS dan Matematika).

Berkas data: `kka-5-4.json` dan `rujukan.json`.

## Capaian Pembelajaran (persis sesuai buku)

> Pemanfaatan dan Pengembangan Kecerdasan Artifisial: Menyimulasikan secara sederhana kerja KA saat mengenali pola, mengklasifikasi benda konkret berdasarkan sifatnya, dan mengetahui bagaimana prediksi sistem KA dipengaruhi input benda konkret. (Buku Guru hlm. 9)

## Tujuan Pembelajaran (persis sesuai buku)

Tabel 4.1 Buku Guru hlm. 176 (sesuai ATP kelas V nomor 11-14, hlm. 10):

1. Menerapkan konsep klasifikasi dalam kehidupan sehari-hari.
2. Memahami bagaimana Kecerdasan Artifisial melakukan klasifikasi.
3. Menerapkan eksperimen klasifikasi manual vs. klasifikasi oleh Kecerdasan Artifisial.
4. Memahami pengaruh data input terhadap hasil klasifikasi Kecerdasan Artifisial.

Indikator TP (Buku Guru hlm. 176): TP 1 menjelaskan klasifikasi secara sederhana, mengidentifikasi contoh sistem klasifikasi sehari-hari, menjelaskan hubungan klasifikasi dengan pola berpikir logis. TP 2 menjelaskan cara KA mengelompokkan benda atau data berdasarkan ciri, menjelaskan cara KA belajar mengenali pola, membuat aturan klasifikasi sederhana. TP 3 menjelaskan klasifikasi manual dan oleh KA, menerapkan eksperimen keduanya, membandingkan hasilnya. TP 4 mengidentifikasi contoh sistem KA yang mengklasifikasi berdasarkan data input, menjelaskan pengaruh perubahan data input, menjelaskan perbedaan hasil karena variasi data input.

## Ringkasan bab

Bab dibuka dengan pertanyaan bagaimana komputer bisa mengelompokkan gambar hewan dan buah. Klasifikasi adalah cara mengelompokkan benda berdasarkan ciri tertentu (warna, ukuran, fungsi), seperti buku di perpustakaan dan barang di supermarket; satu benda bisa masuk lebih dari satu kelompok, dan ini melatih berpikir logis. KA juga mengklasifikasi: belajar dari contoh, mencari persamaan ciri, membuat kelompok, lalu memprediksi data baru (hewan darat, udara, air; kelinci; bebek). Anak membuat aturan klasifikasi (mainan menurut warna atau jenis), membandingkan klasifikasi manual (indra dan logika) dengan klasifikasi oleh KA (sensor dan data), dan belajar bahwa data input yang sedikit atau terlalu mirip menimbulkan data bias (apel merah, kucing putih, kendaraan). Saran waktu 22 JP (BG hlm. 178).

## Subbab A: Klasifikasi dalam Kehidupan Sehari-Hari

Sumber: Buku Guru hlm. 191-197, Buku Siswa hlm. 140-148. TP 1.

**Konsep inti:** klasifikasi adalah cara mengelompokkan benda berdasarkan ciri tertentu (warna, ukuran, fungsi) agar teratur dan mudah ditemukan; satu benda bisa masuk lebih dari satu kelompok, dan mengelompokkan melatih berpikir logis.

**Cara mengajar menurut Buku Guru:** apersepsi dengan dialog Koka tentang mengelompokkan benda di rumah; Tantangan Awal menulis tiga cara pengelompokan dan kuis 5 soal; mengamati rak perpustakaan dan supermarket; Think-Pair-Share tentang manfaat klasifikasi; Permainan Klasifikasi Berganda dengan Kartu Tantangan Klasifikasi; refleksi klasifikasi.

**Aktivitas Buku Siswa:** Bersiap-Siap Belajar, Tantangan Awal, Ayo Mengamati, Aktivitas 1 Think-Pair-Share, Ayo Bereksplorasi, Aktivitas 2 Permainan Klasifikasi Berganda, Ayo Renungkan, Aktivitas 3 Refleksi Klasifikasi.

**Benda dan contoh konkret:** rak buku perpustakaan, rak supermarket, baju berwarna, buku kecil dan besar, alat tulis, mainan, Kartu Tantangan Klasifikasi.

**Bagian materi** (pengelompokan usulan penyusun):

- `apa-itu-klasifikasi` Apa itu klasifikasi?: Di perpustakaan, buku dikelompokkan menurut topiknya: buku cerita, buku pelajaran, dan buku bergambar. Di supermarket, barang ditata di rak makanan, minuman, dan perlengkapan mandi. Tujuannya agar barang yang dicari cepat ditemukan. Cara mengelompokkan benda berdasarkan ciri-ciri tertentu disebut klasifikasi. Kalau semua benda dicampur jadi satu, benda akan sulit ditemukan. Dengan klasifikasi, hidup lebih teratur dan mudah.
- `klasifikasi-berganda` Satu benda, banyak kelompok: Klasifikasi juga melatih cara berpikir logis. Saat mengelompokkan, kamu melihat persamaan, perbedaan, dan alasan benda masuk ke suatu kelompok. Apel dan tomat sama-sama bulat dan merah, tetapi jenisnya berbeda. Hewan bisa dikelompokkan menurut tempat hidupnya: air, darat, atau udara. Hewan juga bisa dikelompokkan menurut makanannya: pemakan tumbuhan dan pemakan daging. Jadi, satu benda atau makhluk bisa masuk ke lebih dari satu kelompok. Cara kelompokmu boleh berbeda dari teman, asalkan alasannya logis. KA juga belajar dengan mengenali pola dari berbagai ciri.

## Subbab B: Bagaimana Kecerdasan Artifisial Melakukan Klasifikasi

Sumber: Buku Guru hlm. 198-203, Buku Siswa hlm. 149-157. TP 2.

**Konsep inti:** KA belajar dari contoh data, mencari persamaan ciri, membuat kelompok, dan memprediksi data baru; makin beragam contoh, makin tepat; klasifikasi butuh aturan yang jelas.

**Cara mengajar menurut Buku Guru:** tampilkan Koka mengamati layar bersama Rafi dan Alya; Aktivitas 4 enam makanan sehat dan gambar KA belajar mengenali kucing; Aktivitas 5 mengelompokkan buah kesukaan Alya menurut warna; langkah KA belajar dari data hewan; Aktivitas 6 Ahli Klasifikasi dengan benda di kelas; renungan rekomendasi video dan pengenalan wajah; aturan klasifikasi mainan; Aktivitas 7 Misi Klasifikasi dengan dua aturan.

**Aktivitas Buku Siswa:** Ayo Mengamati, Aktivitas 4 Apa Persamaannya?, Ayo Bereksplorasi, Aktivitas 5 Kelompokkan Buah Kesukaan Alya, Aktivitas 6 Ahli Klasifikasi, Ayo Renungkan, Aktivitas 7 Misi Klasifikasi.

**Benda dan contoh konkret:** jeruk, stroberi, apel, semangka, wortel, brokoli, pisang, nanas, melon, buah naga, gambar hewan, alat tulis dan isi tas, enam mainan, barang kelas (pensil warna, kuas, globe, model organ tubuh).

**Bagian materi** (pengelompokan usulan penyusun):

- `ka-belajar-mengelompokkan` KA belajar mengelompokkan: Komputer dan robot juga bisa mengklasifikasi dengan bantuan KA. Aplikasi yang menebak gambar kucing atau kelinci belajar dari data dan pola. Mula-mula KA belajar dari contoh, lalu mempelajari ciri yang berbeda, misalnya bentuk telinga. Jika hanya diberi gambar kucing putih, KA bisa bingung melihat kucing hitam. KA mungkin berpikir: ini bukan kucing, karena warnanya hitam. KA tidak bisa menebak sesuatu yang belum pernah ia pelajari. Makin beragam contoh yang diberikan, makin tepat hasil klasifikasi KA.
- `langkah-ka-klasifikasi` Langkah KA mengklasifikasi: Pertama, KA belajar dari data, misalnya gambar hewan beserta cirinya. Kedua, KA mencari persamaan ciri pada data yang diterimanya. Ketiga, KA membuat kelompok, misalnya hewan darat, udara, dan air. Keempat, KA memprediksi kelompok untuk data baru. Kelinci berkaki empat dan hidup di darat, jadi KA memasukkannya ke kelompok hewan darat. Bebek hidup di darat, bersayap, dan bisa berenang, sehingga KA mungkin bingung. Setelah belajar banyak data tentang bebek, KA paham bebek bisa masuk beberapa kelompok sekaligus.
- `aturan-klasifikasi` Membuat aturan klasifikasi: Klasifikasi butuh aturan agar hasilnya teratur. Contoh aturan kelas: buku di rak, alat tulis di kotak pensil, alat peraga di lemari. Langkah 1: pilih benda yang ingin dikelompokkan. Langkah 2: amati cirinya, seperti bentuk, warna, ukuran, suara, atau fungsi. Langkah 3: pilih satu atau dua ciri sebagai aturan. Langkah 4: buat kelompok berdasarkan aturan itu. Tanpa aturan, kita tidak tahu dasar pengelompokan dan hasilnya bisa tidak teratur.

## Subbab C: Klasifikasi Manual dan Klasifikasi oleh Kecerdasan Artifisial

Sumber: Buku Guru hlm. 204-209, Buku Siswa hlm. 158-164. TP 3.

**Konsep inti:** klasifikasi manual dilakukan manusia dengan indra dan logika; klasifikasi oleh KA dilakukan komputer dengan sensor dan data; keduanya punya kelebihan dan kekurangan; KA bisa meleset jika datanya tercampur atau kurang.

**Cara mengajar menurut Buku Guru:** ulangi contoh klasifikasi manual (mainan, cucian, minat anak) lalu contoh digital; anak menulis 3 aplikasi atau alat yang terasa pintar dan berdiskusi kelompok; eksperimen klasifikasi manual dengan 12-15 kartu dan klasifikasi oleh KA lewat simulasi daring ikan dan bukan ikan; studi kasus rekomendasi video; mini proyek Desain Sistem Klasifikasi Pintar.

**Aktivitas Buku Siswa:** Ayo Mengamati, tabel aplikasi atau alat pintar, Ayo Bereksplorasi, Aktivitas 8 Eksperimen Klasifikasi Manual dan Klasifikasi oleh KA, Ayo Renungkan, Studi Kasus Mesin Rekomendasi Video, Mini Proyek Desain Sistem Aplikasi Klasifikasi Pintar.

**Benda dan contoh konkret:** mainan, cucian, kartu gambar hewan, buah, kendaraan, alat musik, karton dan label, laptop atau tablet, aplikasi video, kamera pengenal wajah.

**Bagian materi** (pengelompokan usulan penyusun):

- `manual-dan-ka` Klasifikasi manual dan oleh KA: Klasifikasi manual adalah pengelompokan oleh manusia dengan pengamatan langsung. Klasifikasi oleh KA dilakukan komputer yang belajar dari data lalu mengelompokkan menurut pola. Manusia memakai indra dan logika. KA memakai sensor dan data. Manusia fleksibel dan memahami konteks, tetapi lambat jika bendanya sangat banyak. Hasil manusia juga bisa berbeda-beda antarorang. KA sangat cepat memproses data dalam jumlah besar dan hasilnya konsisten jika datanya bagus. Tetapi KA tidak fleksibel dan bisa meleset jika datanya kurang lengkap.
- `ka-bisa-meleset` Saat KA meleset: Bayangkan kamu ingin menonton video lucu tentang hewan. Aplikasi video malah menampilkan video pertandingan sepak bola. Ternyata adikmu sebelumnya memakai akunmu untuk menonton sepak bola. KA mengira kamu juga suka sepak bola karena datanya tercampur. Cara memperbaikinya: latih ulang KA dengan data yang benar atau pakai akun sendiri. Manusia juga bisa meleset, misalnya kurang memperhatikan benda. Manusia lebih tepat saat menghadapi situasi baru atau butuh penilaian sosial dan budaya.

## Subbab D: Pengaruh Data Input terhadap Hasil Klasifikasi Kecerdasan Artifisial

Sumber: Buku Guru hlm. 209-216, Buku Siswa hlm. 164-176. TP 4.

**Konsep inti:** data input (gambar, suara, teks, angka) adalah bahan belajar KA; data yang sedikit atau terlalu mirip menimbulkan data bias; data yang lengkap dan beragam membuat klasifikasi lebih akurat.

**Cara mengajar menurut Buku Guru:** cerita mengajari KA mengenali apel dengan apel merah saja dan anjing cokelat; Aktivitas 9 kucing berbulu putih; bayangkan KA yang hanya melihat mobil atau sepeda; Aktivitas 10 Data Beragam dengan kartu tantangan; renungan perubahan data; Aktivitas 11 Jejak Belajarku bersama KA; Uji Kompetensi A-D; Pengayaan Teachable Machine atau Permainan Si Cerdas.

**Aktivitas Buku Siswa:** Ayo Mengamati, Aktivitas 9 Kalau Datanya Kurang, Apa yang Terjadi?, Ayo Bereksplorasi, Aktivitas 10 Data Beragam, Ayo Renungkan, Aktivitas 11 Jejak Belajarku bersama KA; Uji Kompetensi A-D; Pengayaan Alternatif 1-2; Refleksi.

**Benda dan contoh konkret:** apel merah dan hijau, anjing cokelat dan putih, kucing putih, hitam, dan belang, mobil, motor, bus, sepeda, kartu tantangan benda sehari-hari, kertas jejak tapak kaki.

**Bagian materi** (pengelompokan usulan penyusun):

- `data-input-dan-bias` Data input dan data bias: Data yang kita berikan kepada KA disebut data input. Data input bisa berupa gambar, suara, teks, atau angka. Dari data input, KA mempelajari pola untuk membuat klasifikasi atau prediksi. Jika KA hanya melihat apel merah, ia bisa tidak mengenali apel hijau. Keadaan ini disebut data bias: KA hanya belajar dari sebagian kecil informasi. Jika KA hanya diberi gambar mobil, ia bisa tidak mengenali motor atau bus sebagai kendaraan. Makin lengkap dan beragam data input, makin akurat hasil klasifikasi KA. Kamu juga begitu: setelah melihat banyak anjing, kamu tahu anjing punya beragam warna.

## Latihan di berkas bab

| Putaran | Fokus | Slot | Jenis soal |
|---|---|---|---|
| p1 | Subbab A: klasifikasi dalam kehidupan sehari-hari (TP 1). | Pengertian klasifikasi, Dasar mengelompokkan, Satu benda, banyak kelompok, Apel dan tomat | pilihan |
| p2 | Subbab B: cara KA melakukan klasifikasi dan aturan klasifikasi (TP 2). | KA butuh data, Persamaan ciri kelompok, Buah menurut warna, Urutan langkah, Aturan klasifikasi mainan | pilihan, urutkan |
| p3 | Subbab C: klasifikasi manual dan klasifikasi oleh KA (TP 3). | Manual atau oleh KA, Indra dan logika, sensor dan data, Kelebihan dan kekurangan, Studi kasus video | pilihan |
| p4 | Subbab D: pengaruh data input terhadap hasil klasifikasi KA (TP 4). | Situasi dan dampak, Data input, Data bias, Data beragam | pasangkan, pilihan |

Asal tiap varian (buku, adaptasi, usulan) dan halamannya ada di `rujukan.json` bagian `soal`.

## Rangkuman

- Klasifikasi adalah cara mengelompokkan benda berdasarkan ciri, misalnya warna, ukuran, atau fungsi.
- Satu benda bisa masuk lebih dari satu kelompok, tergantung aturan yang dipakai.
- KA belajar dari data, mencari persamaan ciri, membuat kelompok, lalu memprediksi data baru.
- Manusia mengklasifikasi dengan indra dan logika; KA dengan sensor dan data. Keduanya punya kelebihan dan kekurangan.
- Makin lengkap dan beragam data input, makin akurat klasifikasi KA; data yang sedikit atau mirip menimbulkan data bias.

## Bagian yang perlu dicek guru

- Elemen dari Tabel 3 BG hlm. 9-10: TP bab ini (ATP no. 11-14) masuk elemen Pemanfaatan dan Pengembangan Kecerdasan Artifisial. CP ditulis persis BG hlm. 9.
- Tabel 3 BG hlm. 10 juga mencantumkan TP 'Memahami bagaimana KA belajar dari data', 'Memahami model klasifikasi sederhana', 'Memahami faktor yang memengaruhi Prediksi KA', dan 'Melakukan eksperimen dengan data' pada elemen yang sama, tetapi daftar ATP kelas V dan Tabel 4.1 hanya memuat 4 TP. Yang dipakai 4 TP Tabel 4.1.
- Prasyarat kka-5-3 dari BG hlm. 178 (konsep KA dari bab sebelumnya).
- Kunci Uji Kompetensi B BG hlm. 222 menulis boneka kelinci 'Cokelat' dan boneka beruang 'Putih', padahal cerita BS hlm. 171 menulis boneka beruang coklat dan boneka kelinci putih (kesalahan buku). Soal p2-e tidak memakai warna boneka.
- Kunci Uji Kompetensi C BG hlm. 223 mencentang BENAR dan SALAH sekaligus untuk pernyataan no. 3. Di app dipakai Tepat, sesuai BS hlm. 158 (KA belajar dari data lalu mengelompokkan menurut pola).
- Kunci Uji Kompetensi D BG hlm. 223 hanya mengulang tabel soal tanpa garis pasangan, dan kolom dampak di tabel sengaja diacak. Pasangan p4-a1 disimpulkan dari isi BS hlm. 164-166.
- Warna buah Aktivitas 5 hanya tampak di gambar BS hlm. 152; tabel warnanya diambil dari kunci BG hlm. 218 (melon 'hijau muda', semangka 'hijau' menurut kulit).
- BG hlm. 185 kunci Tantangan Awal no. 2 merujuk 'Aktivitas 2 (Klasifikasi Berganda)'; cocok dengan BS hlm. 144.
- Buku menyebut merek (YouTube, Code.org AI for Oceans, Teachable Machine, Scratch). Di app ditulis jenis aplikasinya. Simulasi daring (AI for Oceans 'level 2 atau 3', Teachable Machine) tidak dijadikan soal karena butuh situs pihak ketiga; mohon guru menilai kesesuaian usia. Kata 'level' dari buku tidak dipakai di app.
- Aktivitas terbuka tanpa kunci tunggal (Aktivitas 1, 3, 6, 11, mini proyek, refleksi) tidak dijadikan soal; dipakai sebagai bahan materi dan ide interaksi.
- BS hlm. 160 menyebut Koka di Aktivitas 4; BG hlm. 198 menyebut Rafi dan Alya mengamati layar (nama ditulis dua kali di BG).

## Bagian usulan penyusun (bukan dari buku)

- **materi (pembagian 8 bagian)**: Subbab A-D dari buku. A dipecah 2 bagian, B 3, C 2, D 1. Pengelompokan usulan penyusun.
- **materi[].ideInteraksi, ideGame**: Usulan penyusun dari aktivitas buku (Permainan Klasifikasi Berganda, Misi Klasifikasi, Eksperimen Klasifikasi, Data Beragam, Permainan Si Cerdas).
- **latihan**: Putaran, slot, dan sebagian varian disusun penyusun; asal tiap varian di daftar soal. Soal terbuka dan diskusi diubah menjadi pilihan dengan jawaban dari kunci BG; benar/salah ditulis Tepat/Tidak tepat; nama merek aplikasi diganti jenis aplikasinya.
- **latihan.saran**: Diturunkan dari Tindak Lanjut dan Pengenalan Ulang Materi BG hlm. 224-226.
- **bab.konsep, rangkuman, kataKunci, kesalahanUmum**: Ditulis penyusun dari isi buku.
