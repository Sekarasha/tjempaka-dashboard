# TJEMPAKA Social Media Dashboard

Dashboard monitoring media sosial untuk **TJEMPAKA**, brand parfum lokal yang memadukan budaya Indonesia dengan gaya Gen Z (nilai: emansipasi perempuan, kebebasan berekspresi, kepercayaan diri). Dibuat sebagai Tugas Akhir mata kuliah *Product Development for Media Intelligence & OTT Media*, Prodi Produksi Media, Vokasi Universitas Indonesia.

**Demo live:** `https://<username>.github.io/<nama-repo>/` *(ganti setelah GitHub Pages aktif)*

## Untuk siapa dan keputusan apa
- **Pengguna:** tim media sosial TJEMPAKA.
- **Masalah:** performa Instagram, TikTok, YouTube, dan kompetitor tersebar di banyak aplikasi, sehingga sulit dibandingkan.
- **Keputusan yang dibantu:** pillar konten, jam posting, dan kreator mana yang dilanjutkan bulan depan.

Halaman yang tersedia: Overview · Konten · Audiens · Kompetitor · Campaign · Data mentah. Semua grafik bisa difilter (platform, periode, pillar, format, pencarian), dan tab **Data mentah** menampilkan tiap baris beserta link ↗ ke postingan aslinya (drill-down).

## Sumber data: asli vs simulasi

| Tab | Sumber | Baris |
|---|---|---|
| `competitor` | **Asli**: Apify TikTok Scraper, 25 video publik dengan kata kunci "parfum lokal" / "rekomendasi parfum" (Des 2026) | 25 |
| `posts`, `daily_followers`, `comments`, `audience`, `campaign_hashtag`, `event` | **Simulasi** dari `04_Scripts/buat_data_dummy.py`, karena data internal akun TJEMPAKA belum tersedia | ±1.064 |
| `target` | Asumsi target bulanan (pengaturan, bukan data) | 16 |

Proporsi saat ini: **±2% asli, ±98% simulasi**. Dashboard menampilkan proporsi ini di bawah filter, dan kolom **Sumber** di Data mentah menandai tiap baris (Asli · Apify / Simulasi).

Nilai yang tidak disediakan platform ditampilkan sebagai **"Tidak tersedia"**, bukan 0. Contohnya views untuk post Instagram Foto/Carousel.

## Arsitektur singkat
```
Apify (CSV, sekali tarik) ─┐
Template Excel / Google Sheets ─┼─▶ index.html (HTML + CSS + JS, tanpa backend)
Export Meta/TikTok/YouTube Studio ─┘      ├─ detect() + normalise(): kenali jenis file, UTC→WIB, buang duplikat
                                          ├─ rumus deterministik (lihat bawah)
                                          └─ Chart.js 4.4.1 + SheetJS 0.18.5 (cdnjs)
```
- Tidak ada pemanggilan API langsung dari browser. Data Apify ditarik sekali lalu disimpan (cache) sebagai data tertanam, jadi **tidak ada API key** di repo ini dan `.env.example` tidak diperlukan.
- Sentimen komentar dilabeli dengan daftar kata kunci di `CONFIG.SENTIMENT` (bukan AI), sehingga hasilnya bisa diaudit dan dikoreksi.

**Rumus utama**
- Engagement = likes + comments + shares + saves
- ER akun sendiri = engagement ÷ reach (kalau reach kosong, dipakai views); ER kompetitor = engagement ÷ views
- ER kompetitor memakai median, karena video viral membuat rata-rata menyesatkan
- Share of voice = views konten yang menyebut akun X ÷ views semua konten yang menyebut akun

## Cara menjalankan
1. **Online:** buka link demo di atas.
2. **Lokal:** unduh repo, lalu klik dua kali `index.html` (Chrome/Edge). Tidak perlu instalasi.
3. **Data sendiri:** klik tombol **Data**, lalu tarik file CSV/XLSX (Apify, export platform, atau template di `02_Data/`). Detail ada di `PANDUAN.md`.
4. **Membuat ulang data simulasi (opsional):** `pip install pandas openpyxl` lalu `python 04_Scripts/buat_data_dummy.py`.

## Isi repo
| File | Isi |
|---|---|
| `index.html` | Dashboard (satu file) |
| `02_Data/Tjempaka_Data_Template.xlsx` | Template/skema data 8 tab |
| `04_Scripts/buat_data_dummy.py` | Pembuat data simulasi + template |
| `04_Scripts/apify_convert.py` | Konversi CSV Apify TikTok ke tab `competitor` |
| `PANDUAN.md` | Panduan pemakaian |

## Privasi & hak cipta
- File mentah Apify (berisi avatar, bio, dan metadata kreator) **tidak** diunggah ke repo (lihat `.gitignore`). Yang disimpan hanya kolom yang diperlukan dari konten **publik**.
- Tidak ada data pribadi responden atau akun privat. Komentar simulasi tidak memuat nama pengguna.
- Caption dipotong di tampilan dan selalu disertai link ke postingan asli. Hak cipta konten tetap milik kreatornya (UU No. 28/2014). Penanganan data mengikuti prinsip UU PDP No. 27/2022.

## Keterbatasan
- Sebagian besar data (±98%) masih simulasi. Angka akun TJEMPAKA belum mencerminkan performa nyata.
- Importer untuk export asli Meta Business Suite / TikTok Studio belum diuji dengan file sungguhan.
- Sentimen berbasis kata kunci bisa salah membaca sarkasme.

---
Sekarasha Namila Putri · Produksi Media, Vokasi UI · 2026
