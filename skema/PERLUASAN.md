# Perluasan atas Standar Clevora v1

Diputuskan pemilik project pada 2026-12-20: kode mapel ditentukan di sini, pilihan jawaban boleh bergambar, dan batas 5 tujuan pembelajaran dihapus supaya mengikuti buku.

Skema yang dipakai repo ini adalah **`skema/materi-bab.schema.json`**. Berkas itu dibuat otomatis dari `standar-clevora-v1/materi-bab.schema.json` oleh `skema/buat-skema-perluasan.py`. Berkas asli di `standar-clevora-v1/` tidak diubah.

> **Untuk tim pengembang:** `cek-materi.mjs` versi 1 belum mengenal perluasan ini. Berkas bab yang memakai butir 1, 3, atau 4 akan dilaporkan galat oleh pemeriksa lama sampai pemeriksa dan app diperbarui.

## 1. Tujuan pembelajaran tanpa batas 5

`bab.tujuan` memuat **semua** tujuan pembelajaran bab, persis sesuai Buku Guru. Contoh: Matematika kelas 1 bab 1 punya 8 tujuan.

## 2. Kode mapel

`bab.id` = `{kode}-{kelas}-{nomor}`, misalnya `pancasila-1-2`.

| Mapel | Kode | Folder |
|---|---|---|
| Matematika | `mtk` | `matematika` |
| IPAS | `ipas` | `ipas` |
| Bahasa Indonesia | `bin` | `bahasa-indonesia` |
| Bahasa Inggris | `big` | `bahasa-inggris` |
| Pendidikan Pancasila | `pancasila` | `pendidikan-pancasila` |
| PJOK | `pjok` | `pjok` |
| Seni Musik | `musik` | `seni-musik` |
| Seni Rupa | `rupa` | `seni-rupa` |
| Seni Tari | `tari` | `seni-tari` |
| Seni Teater | `teater` | `seni-teater` |
| Pendidikan Agama Islam | `islam` | `pendidikan-agama-islam` |
| Pendidikan Agama Kristen | `kristen` | `pendidikan-agama-kristen` |
| Pendidikan Agama Katolik | `katolik` | `pendidikan-agama-katolik` |
| Pendidikan Agama Hindu | `hindu` | `pendidikan-agama-hindu` |
| Pendidikan Agama Buddha | `buddha` | `pendidikan-agama-buddha` |
| Pendidikan Agama Khonghucu | `khonghucu` | `pendidikan-agama-khonghucu` |
| Kepercayaan terhadap Tuhan YME | `kepercayaan` | `kepercayaan` |
| Koding dan Kecerdasan Artifisial (kelas 5–6) | `kka` | `koding-ka` |

`mtk`, `ipas`, dan `bin` adalah kode yang sudah dipakai app. Sisanya baru, dan skema menolak kode di luar daftar ini.

## 3. Pilihan bergambar

Tiap pilihan pada soal `pilihan` (dan checkpoint video) boleh punya kolom `gambar`: kalimat tentang apa yang tampak.

```json
{
  "id": "mb-p1-a1",
  "jenis": "pilihan",
  "tanya": "Mana yang ada tiga?",
  "pilihan": [
    { "id": "ayunan", "label": "Ayunan", "gambar": "2 ayunan berjajar" },
    { "id": "perosotan", "label": "Perosotan", "gambar": "3 perosotan berjajar" },
    { "id": "sepeda", "label": "Sepeda", "gambar": "4 sepeda anak berjajar" }
  ],
  "kunci": "perosotan",
  "petunjuk": "Hitung satu per satu. Mulai dari kiri.",
  "alasan": "Perosotan ada tiga. Satu, dua, tiga."
}
```

- Bila `gambar` diisi, pilihan tampil sebagai gambar. `label` tetap wajib: dibacakan Kak Tata saat pilihan diketuk dan dipakai di rapor.
- Dalam satu soal, semua pilihan bergambar atau semua tanpa gambar. Jangan dicampur.
- Label tidak boleh membocorkan jawaban. Untuk soal menghitung, label berisi nama benda, bukan jumlahnya.
- Aturan lain tetap: kelas 1–3 paling banyak 3 pilihan.

## 4. Jenis soal baru: `pasangkan`

Untuk soal mencocokkan di Buku Siswa.

```json
{
  "id": "mb-p2-b1",
  "jenis": "pasangkan",
  "tanya": "Hitung. Lalu pasangkan dengan angkanya.",
  "pasangan": [
    { "kiri": "Hidung", "gambarKiri": "Satu hidung, tampak dekat", "kanan": "1" },
    { "kiri": "Mata", "gambarKiri": "Sepasang mata", "kanan": "2" },
    { "kiri": "Jari satu tangan", "gambarKiri": "Satu telapak tangan terbuka", "kanan": "5" }
  ],
  "petunjuk": "Hitung dulu gambarnya. Lalu cari angkanya.",
  "alasan": "Hidung ada satu. Mata ada dua. Jari satu tangan ada lima."
}
```

- 2–4 pasangan, ditulis **sudah berpasangan**. App mengacak sisi kanan.
- Isi sisi kanan tidak boleh ada yang sama, supaya tiap butir hanya punya satu pasangan.
- Satu slot tetap tidak boleh mencampur jenis soal.
- Jenis ini belum ada di app. Sampai tersedia, soal `pasangkan` hanya dipakai bila buku memang memakai soal mencocokkan.
