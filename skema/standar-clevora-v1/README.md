# Standar JSON Materi Bab — versi 1

Panduan menulis materi Clevora dalam bentuk JSON. **Satu bab = satu berkas JSON.** Berkas yang lolos pemeriksa bisa langsung dibaca tim pengembang: soal latihannya masuk ke mesin putaran bertingkat (D-88), materinya menjadi bahan adegan, narasi, dan video.

Isi folder ini:

| Berkas | Guna |
|---|---|
| `README.md` | Panduan ini |
| `materi-bab.schema.json` | JSON Schema: editor (mis. VS Code) memberi isian otomatis, keterangan tiap kolom, dan garis merah bila bentuknya salah |
| `contoh/ipas-5-2.json` | Contoh lengkap: Rangkaian Listrik Sederhana (soal pilihan, kesalahan umum) |
| `contoh/mtk-5-3.json` | Contoh lengkap: Penjumlahan Pecahan (soal pecahan, contoh video + checkpoint) |
| `cek-materi.mjs` | Pemeriksa satu berkas, cukup Node 18+ (dikirim terpisah; di repo Clevora: `pnpm materi:cek`) |

Cara tercepat mulai: salin salah satu contoh, ganti isinya, lalu jalankan pemeriksa.

## 1. Aturan inti

1. Satu bab satu berkas, nama berkas = id bab: `ipas-5-2.json`.
2. Semua id memakai huruf kecil, angka, dan tanda hubung: `rangkaian-tertutup`, `rl-p1-a`. Id unik di seluruh berkas.
3. Latihan = **3–4 putaran** dari mudah ke sulit; tiap putaran **2–5 soal**; tiap soal punya **2–4 versi setara**.
4. Jawaban dihitung kode. Tulis kuncinya; untuk soal pecahan, kode menghitung sendiri dari sukunya.
5. Teks untuk anak: kalimat pendek, tanpa kata "salah", tanpa poin/level/nyawa, tanpa tautan.

## 2. Susunan folder yang disarankan

```
materi-bab.schema.json
cek-materi.mjs
materi/
  kelas-4/ipas-4-2.json
  kelas-5/ipas-5-2.json
  kelas-5/mtk-5-3.json
```

Supaya VS Code memakai skema untuk semua berkas di `materi/`, tambahkan `.vscode/settings.json`:

```json
{
  "json.schemas": [{ "fileMatch": ["materi/**/*.json"], "url": "./materi-bab.schema.json" }]
}
```

Atau tulis di awal tiap berkas: `"$schema": "../../materi-bab.schema.json"` (jalurnya relatif dari berkas itu).

## 3. Memeriksa berkas

```
node cek-materi.mjs materi/
```

Contoh keluaran:

```
✗ materi/kelas-5/ipas-5-2.json — 1 galat, 1 saran
  galat  latihan › putaran ke-1 › slot ke-1 › varian ke-1 › kunci: "nyala" tidak ada di pilihan (menyala, padam).
  saran  latihan › putaran ke-2 › slot ke-1 › varian ke-1 › petunjuk: Hindari kata "salah"; pakai "belum tepat" atau "hampir", lalu tunjukkan caranya.
✓ materi/kelas-5/mtk-5-3.json
```

- **galat** harus diperbaiki; berkas yang masih ada galat belum bisa dipakai.
- **saran** sebaiknya diperbaiki, tapi tidak menghalangi.
- Galat bentuk (kolom hilang, salah eja nama kolom) dilaporkan dulu. Setelah bentuknya beres, isi soal ikut diperiksa.
- JSON lain di folder yang bukan materi (tidak punya `versiStandar`/`bab`) dilewati.

## 4. Isi berkas

Tingkat atas:

| Kolom | Wajib | Isi |
|---|---|---|
| `versiStandar` | ya | Selalu `1` |
| `bab` | ya | Identitas bab |
| `materi` | ya | 1–8 bagian materi |
| `latihan` | ya | Soal latihan dalam putaran |
| `rangkuman` | ya | 2–5 kalimat rangkuman di akhir bab |
| `kataKunci` | tidak | Istilah penting + artinya |
| `kesalahanUmum` | tidak | Anggapan keliru yang sering muncul + pelurusannya |
| `tokohTamu` | tidak | Tokoh sejarah yang hadir di adegan |
| `ideGame` | tidak | Ide game untuk bab ini |
| `video` | tidak | Video + checkpoint |

Kolom yang tidak dikenal ditolak, supaya salah ketik (`rangkum` untuk `rangkuman`) langsung ketahuan.

### `bab`

```json
"bab": {
  "id": "ipas-5-2",
  "kelas": 5,
  "mapel": "ipas",
  "nomor": 2,
  "judul": "Rangkaian Listrik Sederhana",
  "konsep": "rangkaian listrik sederhana (rangkaian tertutup dan terbuka, saklar, bahan penghantar)",
  "tujuan": ["Membedakan rangkaian tertutup dan rangkaian terbuka."],
  "sumber": "opsional: rujukan buku",
  "catatan": "opsional: catatan untuk tim, tidak dilihat anak"
}
```

- `id` = `mapel-kelas-nomor`. Kode mapel yang sudah dipakai app: `mtk`, `ipas`, `bin`. Mapel lain: sepakati kodenya dulu.
- `konsep` dipakai di kalimat rapor orang tua: "... memahami *rangkaian listrik sederhana*".
- Fakta yang perlu dicek guru (tanggal, nama tempat) sebutkan di `catatan`.

### `materi`

Bagian-bagian isi bab, berurutan. Ini bahan untuk adegan interaktif dan narasi Kak Tata.

```json
{
  "id": "tertutup-terbuka",
  "judul": "Rangkaian tertutup dan terbuka",
  "penjelasan": [
    "Listrik keluar dari kutub plus baterai, lewat lampu, lalu kembali ke kutub minus.",
    "Kalau satu kabel lepas, jalannya putus dan lampu padam. Ini rangkaian terbuka."
  ],
  "contoh": ["Saklar lampu di dinding rumah."],
  "ideInteraksi": "Anak menarik ujung kabel yang lepas ke baterai; lampu menyala.",
  "gambar": ["Rangkaian dengan satu kabel lepas dari baterai."]
}
```

- `penjelasan`: 1–8 kalimat yang diucapkan Kak Tata, satu gagasan per kalimat.
- `ideInteraksi`: apa yang **anak lakukan** di layar (mengetuk, menarik, menggeser), bukan hanya menonton.
- `gambar`: gambaran ilustrasi yang dibutuhkan. Gambarnya dibuat tim; cukup ditulis apa yang tampak.

### `latihan`

```
latihan
├── saran        langkah sederhana untuk orang tua per hasil latihan
├── aturan       opsional, kosongkan untuk aturan bawaan
└── putaran (3–4, dari yang paling mudah)
    ├── fokus    apa yang dilatih putaran ini (untuk guru, tidak dilihat anak)
    └── slot (2–5 soal)
        ├── ringkas   nama soal di rapor, ≤ 6 kata
        └── varian (2–4 soal setara)
```

**Cara kerja putaran** (aturan bawaan: 2 percobaan / muncul lagi 1 kali / ulang putaran 1 kali):

1. Anak menjawab soal. Belum tepat → petunjuk → coba sekali lagi.
2. Masih belum tepat → soal itu muncul lagi di akhir putaran, memakai **varian berikutnya**.
3. Masih belum tepat → jawaban dan alasannya dibahas bersama, anak tetap lanjut.
4. Putaran yang masih ada soal dibahas diulang sekali dengan varian lain. Setelah itu anak lanjut, dan bab ditandai untuk orang tua & guru.

Karena itu tiap soal butuh **varian setara**: konsep dan jenisnya sama, angka/benda/ceritanya beda. Varian tidak boleh sama persis, dan satu slot tidak boleh mencampur jenis soal.

`saran` wajib punya tiga isian, masing-masing satu kegiatan sederhana di rumah:

```json
"saran": {
  "baik": "Minta anak menunjukkan saklar lampu di rumah ...",
  "belum-konsisten": "Ajak anak memakai senter ...",
  "perlu-didampingi": "Dampingi dengan senter atau mainan berbaterai ... Bila masih sulit, bicarakan dengan guru."
}
```

`aturan` (opsional): `percobaan` 1–3, `munculLagi` 0–2, `ulangPutaran` 0–2. Angka bawaan masih menunggu validasi akademik; ubah hanya bila bab itu memang butuh.

### Bentuk soal (`jenis`)

| Jenis | Untuk | Sudah tampil di app |
|---|---|---|
| `pilihan` | Pilih satu jawaban, termasuk benar/salah dan menyala/padam | ya |
| `pecahan` | Penjumlahan dua pecahan berpenyebut sama | ya |
| `angka` | Anak mengetik satu bilangan | menyusul (boleh ditulis) |
| `urutkan` | Anak menyusun urutan | menyusul (boleh ditulis) |

**`pilihan`**

```json
{
  "id": "rl-p1-terbuka-a",
  "jenis": "pilihan",
  "tanya": "Lampu di rangkaian ini menyala atau padam?",
  "gambar": "Kabel dari lampu tidak sampai ke kutub minus baterai.",
  "pilihan": [
    { "id": "menyala", "label": "Menyala", "kesalahan": "asal-ada-baterai" },
    { "id": "padam", "label": "Padam" }
  ],
  "kunci": "padam",
  "petunjuk": "Ikuti kabel dari lampu. Apakah kabelnya kembali ke baterai?",
  "alasan": "Kabelnya lepas, jadi jalannya terputus dan lampunya padam.",
  "koreksi": { "menyala": "opsional: kalimat khusus bila anak memilih ini" }
}
```

- 2–4 pilihan (kelas 1–3: paling banyak 3). `kunci` = id pilihan yang tepat.
- Urutan pilihan bisa diacak app, jadi jangan pakai "semua benar" atau "A dan B".
- `petunjuk` menunjukkan cara berpikir, bukan membocorkan jawaban. `alasan` menjelaskan kenapa kuncinya tepat.
- `kesalahan` (opsional) menghubungkan pilihan keliru ke `kesalahanUmum`. Bersama `koreksi`, kolom ini disiapkan untuk koreksi per pilihan dan rapor; layar soal sekarang masih memakai `petunjuk`.
- Boleh ditambah `cerita` (cerita pendek sebelum pertanyaan) atau `kutipan` (kalimat yang ditanyakan).

**`pecahan`**

```json
{ "id": "pp-p1-a1", "jenis": "pecahan", "bentuk": "hitung", "suku": ["1/4", "2/4"] }
```

- `bentuk`: `hitung` (anak menulis hasil), `cerita` (wajib `cerita` + `tanya`), `arsir` (anak mewarnai batang; hasil tidak boleh lebih dari 1, penyebut paling besar 12).
- Penyebut kedua suku harus sama, 2–20. Jawaban yang setara (4/8 untuk 1/2) diterima.
- `kunci` opsional; bila ditulis, kode memeriksa kunci itu cocok dengan hitungannya.
- Koreksi per jenis kesalahan (penyebut ikut dijumlah, dsb.) sudah disediakan app.

**`angka`**: `tanya`, `kunci` (bilangan; desimal memakai titik: `2.5`), `satuan` opsional, `petunjuk`, `alasan`.

**`urutkan`**: `tanya`, `butir` (3–6, ditulis **dalam urutan yang tepat**; app mengacaknya), `petunjuk`, `alasan`.

### `video` (opsional)

```json
"video": {
  "judul": "Video Penjumlahan Pecahan",
  "segmen": [{ "id": "potongan", "narasi": "Pizza ini dipotong menjadi delapan bagian sama besar.", "visual": "Pizza delapan potong." }],
  "checkpoint": [{
    "id": "cp-satu-potong", "setelah": "potongan",
    "tanya": "Satu potong itu berapa bagian pizza?",
    "pilihan": [{ "id": "seperdelapan", "label": "1/8" }, { "id": "setengah", "label": "1/2" }],
    "kunci": "seperdelapan",
    "petunjuk": "Pizzanya dibagi menjadi berapa bagian?",
    "alasan": "Pizza dibagi delapan bagian sama besar, jadi satu potong adalah satu per delapan."
  }]
}
```

Video berhenti di akhir segmen `setelah`, dan anak harus menjawab sebelum lanjut. Satu segmen paling banyak satu checkpoint. Pilihan checkpoint ditulis sama seperti soal `pilihan`.

### Kolom pendukung

```json
"kataKunci": [{ "kata": "saklar", "arti": "Alat untuk menyambung dan memutus jalan listrik." }],
"kesalahanUmum": [{
  "id": "asal-ada-baterai",
  "anggapan": "Lampu pasti menyala asal ada baterai.",
  "pelurusan": "Baterai saja belum cukup. Jalan listriknya harus tersambung melingkar tanpa putus."
}],
"tokohTamu": { "nama": "Isaac Newton", "keterangan": "ilmuwan dari Inggris", "peran": "bertanya-tanya kenapa apel jatuh" },
"ideGame": "Lampu Jalan: anak menyalakan lampu jalan kota ..."
```

Kak Tata selalu menjadi pemandu; tokoh sejarah hadir sebagai tamu.

## 5. Menulis untuk anak

Diperiksa otomatis:

| Aturan | Tingkat |
|---|---|
| Tanpa tautan atau alamat web di teks anak | galat |
| Kalimat paling banyak 20 kata (kelas 1–3: 12 kata) | saran |
| Label pilihan paling banyak 8 kata (kelas 1–3: 5 kata) | saran |
| Hindari "salah", "keliru", "gagal", "bodoh" ("salah satu" boleh). Pakai "belum tepat", "hampir" | saran |
| Hindari poin, skor, level, nyawa, XP, streak, peringkat, koin | saran |
| Di teks yang diucapkan, tulis pecahan dengan kata ("dua per delapan"), bukan 2/8 | saran |
| Hindari kalimat berhuruf kapital semua | saran |

Tidak bisa diperiksa otomatis, tapi tetap berlaku:

- Bahasa Indonesia sederhana, satu gagasan per kalimat, tanpa istilah yang belum dijelaskan.
- Pujian menyebut apa yang dilakukan anak ("Kamu mengikuti kabelnya sampai ujung"), tidak berlebihan.
- Koreksi suportif: tunjukkan caranya, jangan membuat anak merasa bersalah.
- Tanpa batas waktu dan tanpa kalimat yang menekan ("cepat!", "waktu hampir habis").
- Nama anak di cerita boleh nama rekaan yang umum; jangan pakai nama atau data anak sungguhan.
- Fakta (tanggal, tempat, tokoh) harus sesuai buku; yang belum pasti tulis di `bab.catatan`.

## 6. Dikerjakan tim, bukan penulis

- Gambar dan ilustrasi (penulis cukup menggambarkan di `gambar`/`visual`).
- Rekaman suara narasi (semua kalimat yang diucapkan direkam setelah materi disetujui).
- Game dan adegan interaktif (dibangun dari `materi`, `ideInteraksi`, dan `ideGame`).
- Tampilan soal `angka` dan `urutkan`.

## 7. Versi

Versi 1 (2026-12-19): bentuk awal. Perubahan yang membuat berkas lama tidak lolos akan menaikkan `versiStandar` dan dicatat di sini.
