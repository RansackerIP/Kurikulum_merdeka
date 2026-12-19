# Kurikulum Merdeka SD — Sumber Materi Clevora

Bank materi Kurikulum Merdeka jenjang SD untuk aplikasi **Clevora**: pelajaran interaktif ala Duolingo (bukan video), dengan soal yang bisa diulang sampai anak paham sebelum lanjut ke bab berikutnya.

Repo ini dipakai oleh dua pihak:

1. **Tim kreatif** (ilustrator, animator, fx): membaca `materi.md` dan `aset-brief.md` sebagai acuan adegan dan aset.
2. **Mesin aplikasi**: membaca `lesson.json` dan `soal.json` sebagai data terstruktur (lihat skema di `skema/`).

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
    lesson.schema.json       # skema lesson.json
    soal.schema.json         # skema soal.json
    templat/                 # templat kosong keempat file bab + 00-indeks.md
  konten/
    alat-bantu.md            # daftar alat bantu yang dipakai berulang (lintas bab)
    kelas-1/
      matematika/
        00-indeks.md         # daftar bab dan urutannya
        bab-01-nama-bab/
          materi.md
          lesson.json
          soal.json
          aset-brief.md
    kelas-2/ … kelas-6/
```

Urutan tingkat: **kelas → mapel → bab → subbab → lesson**.

## Aturan penamaan

- Nama folder dan file: huruf kecil, pakai tanda hubung, tanpa spasi.
- Folder kelas: `kelas-1` … `kelas-6`.
- Folder mapel (slug): `matematika`, `bahasa-indonesia`, `pendidikan-pancasila`, `ipas`, `pjok`, `seni-rupa`, `seni-musik`, `seni-tari`, `seni-teater`, `bahasa-inggris`, `pendidikan-agama-islam`, dst. Slug yang sama dipakai di dalam ID.
- Folder bab: `bab-NN-judul-singkat`, nomor dua digit sesuai buku. Contoh: `bab-01-membilang-sampai-10`.

### Format ID

| Jenis | Pola | Contoh |
|-------|------|--------|
| Bab | `k{kelas}-{mapel}-b{NN}` | `k1-matematika-b01` |
| Lesson | `{id-bab}-{subbab}-l{N}` | `k1-matematika-b01-a-l1` |
| Soal | `{id-bab}-s{NNN}` | `k1-matematika-b01-s001` |
| Aset khusus bab | `{id-bab}-ast{NN}` | `k1-matematika-b01-ast01` |
| Alat bantu (lintas bab) | `alat-{nama}` | `alat-bingkai-10` |

Subbab ditulis huruf kecil sesuai buku (`a`, `b`, `c`, …).

**Buku tanpa subbab A, B, C** (mis. Bahasa Indonesia, yang dibagi per kegiatan): tiap kegiatan di tabel Tujuan Pembelajaran Buku Guru menjadi satu subbab, diberi kode A, B, C sesuai urutan buku, lalu dipecah jadi 2–4 lesson. Pemetaan ini ditandai sebagai usulan (`"pembagian": "usulan"`) dan dicatat di `materi.md`. (Keputusan pemilik project, 2026-12-19.)

## Alur kerja per bab

1. Pastikan Buku Guru dan Buku Siswa untuk kelas dan mapel itu sudah ada di `sumber/`.
2. Buat folder bab di `konten/kelas-N/mapel/` dari templat di `skema/templat/`.
3. Isi keempat file:
   - `materi.md`: ringkasan materi per subbab, ditulis ulang dengan kalimat sendiri, dengan nomor halaman sumber.
   - `lesson.json`: data per lesson (2–4 lesson per subbab), sesuai `skema/lesson.schema.json`.
   - `soal.json`: soal latihan, kunci, dan penjelasan, sesuai `skema/soal.schema.json`.
   - `aset-brief.md`: daftar ilustrasi, animasi, dan efek beserta deskripsinya.
4. Catat alat bantu baru di `konten/alat-bantu.md`.
5. Perbarui `00-indeks.md` mapel dan `status.md`.
6. Commit dengan pesan jelas, contoh: `Matematika kelas 1 bab 1: membilang sampai 10`.

## Prinsip isi

- Buku Guru → tujuan pembelajaran, urutan, cara mengajar. Buku Siswa → soal dan gambar.
- Capaian Pembelajaran (CP) dan Tujuan Pembelajaran (TP) ditulis **persis sesuai buku**.
- Tidak mengarang di luar isi buku. Yang tidak jelas ditanyakan dulu.
- Bahasa sesuai usia dan fase. Kelas 1: kalimat sangat pendek dan sederhana.
- Utamakan benda konkret sehari-hari yang dikenal anak Indonesia, termasuk anak di daerah tertinggal.
- Pembagian lesson yang merupakan usulan (bukan dari buku) ditandai `"pembagian": "usulan"`.

## Status bab

`mentah` → `olah` → `review-guru` → `final`

Status `final` hanya ditetapkan pemilik project setelah dicek guru penasihat. Lihat `status.md`.

## Validasi JSON

Skema memakai JSON Schema draft 2020-12. Contoh validasi:

```
npx ajv-cli validate --spec=draft2020 -s skema/lesson.schema.json -d "konten/kelas-1/matematika/bab-01-*/lesson.json"
npx ajv-cli validate --spec=draft2020 -s skema/soal.schema.json -d "konten/kelas-1/matematika/bab-01-*/soal.json"
```
