# Kurikulum Merdeka SD — Sumber Materi Clevora

Bank materi Kurikulum Merdeka jenjang SD untuk aplikasi **Clevora**: pelajaran interaktif ala Duolingo (bukan video), dengan soal yang bisa diulang sampai anak paham sebelum lanjut ke bab berikutnya.

Repo ini dipakai oleh dua pihak:

1. **Tim kreatif** (ilustrator, animator, fx): membaca `materi.md` dan `aset-brief.md` sebagai acuan adegan dan aset.
2. **Mesin aplikasi**: membaca berkas bab Standar Clevora (mis. `mtk-1-1.json`) sebagai data terstruktur.

## Jenjang dan fase

| Fase | Kelas |
|------|-------|
| A | 1–2 |
| B | 3–4 |
| C | 5–6 |

Sumber utama: Buku Panduan Guru dan Buku Siswa terbitan Kemendikbudristek.

## Struktur folder

```
Kurikulum_merdeka/
  README.md
  status.md                  # progres tiap bab
  sumber/                    # PDF buku asli (lihat sumber/README.md)
  cp/                        # Capaian Pembelajaran per fase & mapel
  skema/
    standar-clevora-v1/      # Standar JSON Materi Bab Clevora asli: panduan, skema, pemeriksa, contoh
    materi-bab.schema.json   # skema yang dipakai repo ini: Standar v1 + perluasan
    PERLUASAN.md             # isi perluasan: kode mapel, pilihan bergambar, pasangkan, tujuan tanpa batas
    rujukan.schema.json      # skema rujukan.json
    templat/                 # templat file bab + 00-indeks.md
    contoh/                  # contoh aset-brief
  konten/
    alat-bantu.md            # daftar alat bantu yang dipakai berulang (lintas bab)
    kelas-1/
      matematika/
        00-indeks.md         # daftar bab dan urutannya
        bab-01-nama-bab/
          mtk-1-1.json       # data bab untuk app (Standar Clevora v1)
          rujukan.json       # CP, semua TP, prasyarat, subbab, halaman, asal soal
          materi.md          # ringkasan untuk tim
          aset-brief.md      # brief ilustrasi, animasi, efek suara
    kelas-2/ … kelas-6/
```

## Format data bab

Sejak 2026-12-19 (keputusan pemilik project) data bab memakai **Standar JSON Materi Bab Clevora v1** (`skema/standar-clevora-v1/README.md`): satu bab = satu berkas JSON bernama id bab, berisi `bab`, `materi` (1–8 bagian), `latihan` (3–4 putaran × 2–5 soal × 2–4 varian setara), dan `rangkuman`.

Standar itu menolak kolom tambahan, jadi data buku yang tidak punya tempat di sana disimpan di **`rujukan.json`** (`skema/rujukan.schema.json`):

- Capaian Pembelajaran dan Tujuan Pembelajaran persis sesuai buku, lengkap dengan halaman sumbernya.
- Fase, elemen, prasyarat bab, status.
- Subbab buku (A, B, C, …), halaman sumbernya, dan bagian `materi` mana yang memuatnya.
- Asal tiap varian soal: `buku`, `adaptasi`, atau `usulan`.
- Daftar bagian yang bukan dari buku (rangkuman, saran orang tua, konsep, ide interaksi, ide game, dsb.).

`rujukan.json` tidak punya kolom `bab` atau `versiStandar`, sehingga dilewati pemeriksa.

### Memeriksa

```
node skema/standar-clevora-v1/cek-materi.mjs konten/
python3 skema/cek-bab.py konten/kelas-1/matematika/bab-01-ayo-membilang-sampai-dengan-10
```

`skema/cek-bab.py` memeriksa berkas bab terhadap skema perluasan dan `rujukan.json` terhadap skemanya, plus aturan isi (kunci ada di pilihan, id unik, panjang kalimat kelas 1-3, kecocokan TP/materiId/varianId antara berkas bab dan rujukan.json). Butuh paket Python `jsonschema`.

Berkas yang masih ada **galat** selain galat perluasan (lihat di bawah) belum boleh berstatus `review-guru`. Bentuk berkas juga divalidasi terhadap `skema/materi-bab.schema.json`.

### Perluasan atas standar

Atas keputusan pemilik project (2026-12-20), repo ini memakai `skema/materi-bab.schema.json`, yaitu Standar v1 ditambah empat hal (rinci di `skema/PERLUASAN.md`):

1. `bab.tujuan` memuat semua tujuan pembelajaran sesuai buku, tanpa batas 5.
2. Kode mapel untuk semua mapel SD (`big`, `pancasila`, `pjok`, `musik`, `islam`, dst.).
3. Pilihan jawaban boleh bergambar (`pilihan[].gambar`).
4. Jenis soal baru `pasangkan` untuk soal mencocokkan.

`cek-materi.mjs` versi 1 belum mengenal perluasan ini dan akan melaporkannya sebagai galat. Galat lain tetap harus diperbaiki. Jenis `angka`, `urutkan`, dan `pasangkan` belum tampil di app.

## Aturan penamaan

- Nama folder dan file: huruf kecil, pakai tanda hubung, tanpa spasi.
- Folder kelas: `kelas-1` … `kelas-6`.
- Folder mapel: `matematika`, `bahasa-indonesia`, `pendidikan-pancasila`, `ipas`, `pjok`, `seni-rupa`, `seni-musik`, `seni-tari`, `seni-teater`, `bahasa-inggris`, `pendidikan-agama-islam`, dst.
- Folder bab: `bab-NN-judul-singkat`, nomor dua digit sesuai buku. Contoh: `bab-01-membilang-sampai-10`.

### Format ID

| Jenis | Pola | Contoh |
|-------|------|--------|
| Bab | `{kode-mapel}-{kelas}-{nomor}` (kode di `skema/PERLUASAN.md`) | `mtk-1-1`, `bin-1-1`, `pancasila-1-1` |
| Bagian materi, putaran, slot, varian | huruf kecil, angka, tanda hubung; unik dalam satu berkas | `bilangan-1-5`, `mb-p1-a1` |
| Aset khusus bab | `{id-bab}-ast{NN}` | `mtk-1-1-ast01` |
| Alat bantu (lintas bab) | `alat-{nama}` | `alat-bingkai-10` |

**Buku tanpa subbab A, B, C** (mis. Bahasa Indonesia, yang dibagi per kegiatan): tiap kegiatan di tabel Tujuan Pembelajaran Buku Guru menjadi satu subbab, diberi kode A, B, C sesuai urutan buku, dan ditandai `"pembagian": "usulan"` di `rujukan.json`. (Keputusan pemilik project, 2026-12-19.)

Tiap subbab buku dipetakan ke satu atau lebih bagian `materi`. Karena standar membatasi 8 bagian per bab, subbab yang berdekatan boleh digabung; pemetaannya dicatat di `rujukan.json`.

## Alur kerja per bab

1. Pastikan Buku Guru dan Buku Siswa untuk kelas dan mapel itu sudah ada di `sumber/`.
2. Buat folder bab di `konten/kelas-N/mapel/` dari templat di `skema/templat/`.
3. Isi keempat file:
   - `{id-bab}.json`: data bab sesuai Standar Clevora v1.
   - `rujukan.json`: data buku pendamping.
   - `materi.md`: ringkasan materi per subbab, ditulis ulang dengan kalimat sendiri, dengan nomor halaman sumber.
   - `aset-brief.md`: daftar ilustrasi, animasi, dan efek beserta deskripsinya.
4. Jalankan pemeriksa sampai tanpa galat.
5. Catat alat bantu baru di `konten/alat-bantu.md`.
6. Perbarui `00-indeks.md` mapel dan `status.md`.
7. Commit dengan pesan jelas, contoh: `Matematika kelas 1 bab 1: membilang sampai 10`.

## Prinsip isi

- Buku Guru → tujuan pembelajaran, urutan, cara mengajar. Buku Siswa → soal dan gambar.
- Capaian Pembelajaran (CP) dan Tujuan Pembelajaran (TP) ditulis **persis sesuai buku**.
- Tidak mengarang di luar isi buku. Yang tidak jelas ditanyakan dulu.
- Bahasa sesuai usia dan fase. Kelas 1: kalimat sangat pendek dan sederhana.
- Utamakan benda konkret sehari-hari yang dikenal anak Indonesia, termasuk anak di daerah tertinggal.
- Semua yang merupakan usulan (bukan dari buku) dicatat di `rujukan.json` dan disebut di `bab.catatan`.
- Aturan menulis untuk anak mengikuti Standar Clevora: kelas 1–3 maksimal 12 kata per kalimat, tanpa kata "salah", tanpa poin/level/nyawa.

## Status bab

`mentah` → `olah` → `review-guru` → `final`

Status `final` hanya ditetapkan pemilik project setelah dicek guru penasihat. Lihat `status.md`.
