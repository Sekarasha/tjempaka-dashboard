# Panduan Proyek Dashboard TJEMPAKA (v3)

Dashboard monitoring media sosial brand parfum TJEMPAKA (Instagram, TikTok, YouTube) + pemantauan kompetitor/kreator.

## Isi folder

| Folder / file | Isi |
|---|---|
| `01_Dashboard/Tjempaka_Dashboard.html` | Dashboard. Buka dengan Chrome/Edge (klik dua kali). |
| `02_Data/Tjempaka_Data_Template.xlsx` | Template data. Tab `competitor` berisi 25 video asli hasil Apify; tab lain data contoh. |
| `02_Data/raw/` | Simpan file mentah apa adanya: CSV Apify, export Meta Business Suite / TikTok Studio / YouTube Studio. |
| `03_Dokumen/` | PPT, laporan, screenshot. |
| `04_Scripts/` | Script pembuat data contoh & konversi Apify (opsional). |
| `CLAUDE.md` | Konteks proyek untuk Claude Code. |

## Pengaturan pertama (sekali saja)

Buka `Tjempaka_Dashboard.html` dengan Notepad/VS Code, cari `CONFIG` di bagian atas:

- `OWN_ACCOUNTS` → isi username akun TJEMPAKA (tanpa @). Postingan dari akun ini dihitung milik kita, akun lain = kompetitor/kreator.
- `CAMPAIGN` → tanggal mulai & selesai campaign, supaya fase Sebelum/Selama/Sesudah terisi otomatis.
- `PILLAR_KEYWORDS` → kata kunci caption untuk menebak content pillar kalau kolom pillar kosong.

## Memasukkan data (tanpa diolah)

Tombol **Data** → tarik file ke kotak upload (bisa beberapa file sekaligus). Dashboard mengenali:

| File | Masuk ke |
|---|---|
| Apify **TikTok Scraper** (CSV/XLSX/JSON) | Kompetitor & kreator. Postingan akun sendiri → Postingan kita. |
| Apify **Instagram Scraper** | Sama seperti di atas. |
| Apify **TikTok Comments Scraper** | Komentar (sentimen & keyword dilabeli otomatis — cek ulang sampelnya). |
| Export konten **Meta Business Suite / TikTok Studio / YouTube Studio** | Postingan kita (kolom dikenali dari namanya). |
| Template Excel TJEMPAKA | Mengganti tab yang sama. |

Setelah upload, panel menampilkan jenis file yang terdeteksi, jumlah baris, dan ke mana datanya masuk.
Waktu dari Apify (UTC) otomatis dikonversi ke WIB. Duplikat (ID/link sama) dibuang.

**Belum diuji dengan file export asli Meta/TikTok Studio** — kalau ada kolom yang tidak terbaca,
kirim satu contoh file-nya supaya nama kolomnya bisa ditambahkan ke `ALIAS`.

## Fitur

- **Filter global**: platform, periode (7/30/90 hari, semua, kustom), pillar, format, dan pencarian teks — berlaku ke semua halaman. Klik batang pillar/format atau baris platform juga memfilter.
- **Performa per jam (WIB)**: periode ini vs periode lalu, jadi naik/turunnya per jam terlihat. Klik titik → lihat post di jam itu.
- **Kompetitor**: akun yang paling sering disebut (share of voice), engagement per akun, jam posting kompetitor, hashtag teratas, konten teratas, kreator potensial. Filter kata kunci pencarian & wilayah (Indonesia / semua negara).
- **Data mentah**: tabel lengkap tiap dataset, bisa dicari, diurutkan, di-export CSV, dan tiap baris punya link ke postingan aslinya.

## Rumus (untuk laporan)

- Engagement = likes + comments + shares + saves
- ER akun sendiri = engagement ÷ reach (kalau reach tidak ada, dipakai views)
- ER kompetitor = engagement ÷ views (reach kompetitor tidak bisa di-scrape)
- ER median kompetitor dipakai karena video viral membuat rata-rata menyesatkan
- Share of voice = views konten yang menyebut akun X ÷ views semua konten yang menyebut akun
- Target periode = target bulanan × (hari periode ÷ 30); target tidak ditampilkan saat filter pillar/format/pencarian aktif

## Tanda masalah (oranye)

ER < target · reach platform turun ≥10% (basis ≥1.000) · capaian < 80% target · komentar negatif ≥15% · ER pillar/format < 75% rata-rata.
