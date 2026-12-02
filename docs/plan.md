# Rencana Implementasi: Game Poker Terminal

> Dokumen ini menjelaskan **cara berpikir** dan **logika kerja** setiap fitur sebelum menulis kode.
> Pendekatan ini ditujukan untuk pemula yang baru belajar pemrograman.

---

## Gambaran Besar Sistem

Sebelum masuk ke detail masing-masing anggota, pahami dulu **alur besar permainan ini dari awal sampai akhir**:

```mermaid
flowchart TD
    A([🟢 Program Dimulai]) --> B[Anggota 1: Buat & Kocok 52 Kartu]
    B --> C[Anggota 2: Bagi Kartu ke Pemain, CPU, dan Meja]
    C --> D[Anggota 6: Tampilkan Kartu Sesuai Fase\nPRE-FLOP → FLOP → TURN → RIVER]
    D --> E{Anggota 6: Input Pemain\nCheck/Call atau Fold?}
    E -- Fold --> F[Anggota 5: CPU Menang Langsung]
    E -- Check/Call --> G{Anggota 5: Keputusan CPU\n85% Lanjut / 15% Fold}
    G -- Fold --> G1[Anggota 5: Pemain Menang Langsung]
    G -- Lanjut --> H[Anggota 3: Evaluasi Kombinasi Pemain]
    H --> I[Anggota 3: Evaluasi Kombinasi CPU]
    I --> J[Anggota 4: Bandingkan Nilai, Tentukan Pemenang]
    F --> K[Anggota 6: Tampilkan Pemenang]
    G1 --> K
    J --> K
    K --> L{Main Lagi?}
    L -- ya --> B
    L -- tidak --> M([🔴 Program Selesai])
```

---

## Pembagian Tugas & Logika Berpikir

---

###  Anggota 1 — Struktur Data dan Generator Dek

**Apa yang harus dibuat?**
Membuat 52 kartu remi di dalam memori komputer dan mengacaknya.

---

#### 💡 Cara Berpikir

**Langkah 1 — Bayangkan sebuah kartu fisik**

Pegang satu kartu remi di tangan Anda. Kartu itu punya **dua informasi**:
- Angkanya: misalnya `7`, `Jack`, `Ace`
- Simbolnya: misalnya `♠ Spade`, `♥ Heart`

Di komputer, satu kartu bisa kita simpan sebagai **sepasang data** — angka dan simbol. Inilah yang disebut `tuple` di Python: `(angka, simbol)`.

Contoh: kartu `7 of Spades` disimpan sebagai `(7, 'Spades')`.

---

**Langkah 2 — Bayangkan seluruh kartu**

Kartu remi standar punya:
- **4 simbol**: Spades, Hearts, Diamonds, Clubs
- **13 angka per simbol**: 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 (Jack), 12 (Queen), 13 (King), 14 (Ace)
- Total: 4 × 13 = **52 kartu**

Cara membuatnya: bayangkan Anda menulis semua kartu satu per satu ke dalam daftar. Anda bisa melakukannya dengan **dua perulangan bersarang** (perulangan di dalam perulangan):
- Perulangan luar: untuk setiap **simbol**
- Perulangan dalam: untuk setiap **angka**

Setiap kali dua perulangan bertemu, gabungkan hasilnya menjadi satu kartu dan masukkan ke dalam daftar besar.

---

**Langkah 3 — Kocok kartunya**

Setelah 52 kartu tersusun rapi dalam daftar, kita perlu mengacak urutannya. Bayangkan seperti mengocok kartu fisik — tapi di komputer, kita minta Python melakukannya otomatis menggunakan **modul `random`** bawaan Python.

---

####  Ringkasan Tugas Anggota 1

| No | Tugas | Penjelasan Sederhana |
|----|-------|----------------------|
| 1 | Buat representasi satu kartu | Sepasang data: `(angka, simbol)` |
| 2 | Buat daftar 4 simbol | List berisi 4 nama simbol kartu |
| 3 | Buat daftar 13 angka | Angka dari 2 sampai 14 |
| 4 | Gabungkan jadi 52 kartu | Dua perulangan bersarang |
| 5 | Kocok daftar kartu | Gunakan fungsi acak dari modul `random` |
| 6 | Kembalikan hasil deck | Daftar 52 kartu siap dipakai anggota lain |

---

#### 🔄 Alur Logika (Diagram)

```mermaid
flowchart TD
    A[Mulai] --> B[Siapkan daftar 4 simbol]
    B --> C[Siapkan daftar angka 2 sampai 14]
    C --> D{Untuk setiap simbol...}
    D --> E{Untuk setiap angka...}
    E --> F[Buat pasangan: angka + simbol]
    F --> G[Masukkan ke daftar deck]
    G --> E
    E -- selesai --> D
    D -- selesai --> H[Kocok daftar deck secara acak]
    H --> I[Deck siap: 52 kartu teracak]
```

---

---

### Anggota 2 — Sistem Pembagian Kartu

**Apa yang harus dibuat?**
Mengambil kartu dari deck dan membagikannya ke tiga tempat: tangan pemain, tangan CPU, dan meja.

---

#### 💡 Cara Berpikir

**Langkah 1 — Bayangkan Bandar di meja kartu**

Bandar memegang setumpuk kartu (deck). Ia mengambil kartu **satu per satu dari tumpukan teratas** dan memberikannya ke pemain yang tepat.

Di komputer, `pop()` adalah cara mengambil satu kartu dari ujung daftar. Setiap kali `pop()` dipanggil, satu kartu **hilang dari deck** dan **berpindah ke tangan pemain**.

> **Analogi**: bayangkan deck seperti tumpukan buku. `pop()` = ambil buku paling atas dari tumpukan.

---

**Langkah 2 — Siapa mendapat berapa kartu?**

| Penerima | Jumlah Kartu | Keterangan |
|----------|-------------|------------|
| Pemain (Anda) | 2 kartu | Kartu tertutup |
| CPU | 2 kartu | Tertutup sampai showdown atau ronde berakhir |
| Meja (komunitas) | 5 kartu | Dibuka bertahap: 0, 3, 4, lalu 5 kartu |

Total kartu yang dibagikan: **9 kartu** dari 52.

---

**Langkah 3 — Urutan pembagian**

Bandar tidak boleh asal membagikan. Urutan yang benar:
1. Ambil dari deck → masukkan ke kartu pemain (lakukan 2 kali)
2. Ambil dari deck → masukkan ke kartu CPU (lakukan 2 kali)
3. Ambil dari deck → masukkan ke kartu meja (lakukan 5 kali)

---

####  Ringkasan Tugas Anggota 2

| No | Tugas | Penjelasan Sederhana |
|----|-------|----------------------|
| 1 | Buat 3 daftar kosong | Satu untuk pemain, CPU, dan meja |
| 2 | Bagikan 2 kartu ke pemain | Ambil dari deck 2 kali, masukkan ke daftar pemain |
| 3 | Bagikan 2 kartu ke CPU | Ambil dari deck 2 kali, masukkan ke daftar CPU |
| 4 | Bagikan 5 kartu ke meja | Ambil dari deck 5 kali, masukkan ke daftar meja |
| 5 | Kembalikan ketiga daftar | Daftar siap dipakai anggota lain |

---

#### 🔄 Alur Logika (Diagram)

```mermaid
flowchart TD
    A[Terima deck dari Anggota 1] --> B[Buat 3 daftar kosong: pemain, CPU, meja]
    B --> C[Pop kartu dari deck → masuk ke daftar pemain]
    C --> D[Pop kartu dari deck → masuk ke daftar pemain]
    D --> E[Pop kartu dari deck → masuk ke daftar CPU]
    E --> F[Pop kartu dari deck → masuk ke daftar CPU]
    F --> G[Pop 5 kartu dari deck → masuk ke daftar meja]
    G --> H[Kembalikan: kartu_pemain, kartu_cpu, kartu_meja]
```

---

---

### Anggota 3 — Pendeteksi Kombinasi Kartu

**Apa yang harus dibuat?**
Membaca 7 kartu milik seorang pemain dan menentukan kombinasi terbaik: High Card, One Pair, atau Two Pair.

---

#### 💡 Cara Berpikir

**Langkah 1 — Apa itu 7 kartu?**

Saat pemain lanjut (Check/Call) sampai showdown, ia menggabungkan:
- 2 kartu tangan miliknya
- 5 kartu komunitas dari meja

Total: **7 kartu**. Dari 7 kartu ini, kita cari kombinasi terbaik.

---

**Langkah 2 — Cara mendeteksi kombinasi**

Kita hanya perlu **menghitung seberapa sering setiap angka muncul** dari 7 kartu tersebut.

Bayangkan Anda punya 7 kartu: `[3, 7, 7, 10, 3, King, Ace]`

Hitung kemunculan setiap angka:
- Angka 3 → muncul **2 kali**
- Angka 7 → muncul **2 kali**
- Angka 10 → muncul **1 kali**
- Angka 13 (King) → muncul **1 kali**
- Angka 14 (Ace) → muncul **1 kali**

Hasilnya kita simpan dalam **kamus (dictionary)**:
```
{ 3: 2, 7: 2, 10: 1, 13: 1, 14: 1 }
```

---

**Langkah 3 — Membaca kamus untuk menentukan kombinasi**

Setelah punya kamus, baca nilainya:

| Kondisi yang dicari | Kombinasi |
|---------------------|-----------|
| Ada **dua** angka berbeda yang masing-masing muncul **2 kali** | Two Pair |
| Ada **satu** angka yang muncul tepat **2 kali** | One Pair |
| Semua angka hanya muncul **1 kali** | High Card |

> **Urutan pengecekan penting!** Cek Two Pair dulu, baru One Pair, baru High Card. Karena Two Pair lebih kuat dari One Pair.

---

**Langkah 4 — Simpan informasi tambahan**

Selain nama kombinasinya, kita juga simpan **angka-angka penting** dari kombinasi itu. Ini dibutuhkan Anggota 4 untuk menyelesaikan seri.

Contoh:
- Jika One Pair dengan angka 7 → simpan `[7, 13, 10, 4]` (angka pair + 3 kicker terbesar)
- Jika Two Pair dengan angka 3 dan 7 → simpan `[7, 3, 14]` (pair besar, pair kecil, kicker) ← diurutkan dari besar ke kecil
- Jika High Card → simpan `[14, 13, 10, 7, 3]` ← lima angka terbesar, diurutkan dari besar ke kecil

Hasil fungsi dikembalikan sebagai dictionary:

```python
{
    "kombinasi": "One Pair",
    "level_peringkat": 2,
    "nilai_pendukung": [7, 13, 10, 4]
}
```

---

####  Ringkasan Tugas Anggota 3

| No | Tugas | Penjelasan Sederhana |
|----|-------|----------------------|
| 1 | Terima 7 kartu pemain | Gabungan kartu tangan + kartu meja |
| 2 | Hitung frekuensi setiap angka | Pakai dictionary |
| 3 | Cek apakah Two Pair | Ada 2 pasang angka berbeda |
| 4 | Cek apakah One Pair | Ada 1 pasang angka |
| 5 | Fallback ke High Card | Jika tidak ada pasangan |
| 6 | Kembalikan kombinasi + angka pendukung | Dictionary berisi `kombinasi`, `level_peringkat`, dan `nilai_pendukung` |

---

#### 🔄 Alur Logika (Diagram)

```mermaid
flowchart TD
    A[Terima 7 kartu] --> B[Ambil hanya angkanya saja dari setiap kartu]
    B --> C[Hitung frekuensi tiap angka → simpan di dictionary]
    C --> D{Ada 2 angka berbeda\nyang muncul 2 kali?}
    D -- Ya --> E[Hasil: Two Pair\nSimpan kedua pasangan + kicker]
    D -- Tidak --> F{Ada 1 angka\nyang muncul 2 kali?}
    F -- Ya --> G[Hasil: One Pair\nSimpan angka pasangan + kicker]
    F -- Tidak --> H[Hasil: High Card\nSimpan 5 angka tertinggi]
    E --> I[Kembalikan kombinasi + level_peringkat + nilai_pendukung]
    G --> I
    H --> I
```

---

---

### Anggota 4 — Sistem Penentuan Pemenang

**Apa yang harus dibuat?**
Membandingkan hasil evaluasi kartu pemain dan CPU, lalu memutuskan siapa yang menang.

---

#### 💡 Cara Berpikir

**Langkah 1 — Berikan bobot nilai pada setiap kombinasi**

Agar bisa dibandingkan, setiap nama kombinasi perlu diubah menjadi **angka**:

| Kombinasi | Bobot Nilai |
|-----------|-------------|
| High Card | 1 |
| One Pair | 2 |
| Two Pair | 3 |

> **Analogi**: seperti nilai ujian — siapa nilai lebih tinggi, dia menang.

---

**Langkah 2 — Bandingkan bobot nilai dulu**

Ambil hasil dari Anggota 3 untuk pemain dan CPU. Gunakan nilai `level_peringkat` yang sudah dihitung. Bandingkan:
- Jika bobot pemain > bobot CPU → **Pemain menang**
- Jika bobot CPU > bobot pemain → **CPU menang**
- Jika bobotnya sama → **lanjut ke Langkah 3**

---

**Langkah 3 — Jika seri, bandingkan angka kartu**

Ingat Anggota 3 menyimpan angka pendukung? Sekarang saatnya dipakai.

Contoh skenario seri:
- Pemain: `One Pair` dengan `nilai_pendukung = [9, 13, 10, 4]`
- CPU: `One Pair` dengan `nilai_pendukung = [7, 13, 10, 4]`

Bandingkan angka pertamanya: 9 > 7 → **Pemain menang!**

Jika angka pertama pun sama, lanjut bandingkan angka kedua, ketiga, dst. (termasuk kicker). Jika semua angka persis sama → **Seri**.

> **Analogi**: seperti membandingkan dua tanggal. Bandingkan tahun dulu. Kalau sama, bandingkan bulan. Kalau masih sama, bandingkan hari.

---

**Langkah 4 — Tangani kemungkinan seri total**

Jika semua angka persis sama → hasilnya **Seri / Draw**.

---

####  Ringkasan Tugas Anggota 4

| No | Tugas | Penjelasan Sederhana |
|----|-------|----------------------|
| 1 | Buat tabel bobot kombinasi | High Card=1, One Pair=2, Two Pair=3 |
| 2 | Terima hasil evaluasi pemain dan CPU | Dari Anggota 3 |
| 3 | Bandingkan bobot kombinasi | Nilai lebih tinggi = menang |
| 4 | Jika seri, bandingkan angka pendukung | Satu per satu dari terbesar |
| 5 | Kembalikan nama pemenang | "Pemain", "CPU", atau "Seri" |

---

#### 🔄 Alur Logika (Diagram)

```mermaid
flowchart TD
    A[Terima hasil evaluasi pemain & CPU] --> B[Ambil level_peringkat dari masing-masing]
    B --> C{Bobot pemain\nvs bobot CPU}
    C -- Pemain lebih besar --> D[Pemain Menang]
    C -- CPU lebih besar --> E[CPU Menang]
    C -- Sama --> F[Ambil angka pendukung dari masing-masing]
    F --> G{Bandingkan angka pertama}
    G -- Pemain lebih besar --> D
    G -- CPU lebih besar --> E
    G -- Sama --> H{Masih ada angka\nberikutnya?}
    H -- Ya --> G
    H -- Tidak --> I[Seri / Draw]
```

---

---

### Anggota 5 — Pengendali Alur dan CPU

**Apa yang harus dibuat?**
Mengatur urutan semua fase permainan dari awal sampai akhir, termasuk menentukan kapan CPU lanjut atau fold.

---

#### 💡 Cara Berpikir

**Langkah 1 — Bayangkan sutradara film**

Anggota 5 adalah **sutradara**. Ia tidak berakting sendiri, tapi ia yang memutuskan siapa tampil kapan:
- "Sekarang giliran Anggota 1, buat deck dulu."
- "Oke, sekarang Anggota 2, bagikan kartu."
- "Sekarang Anggota 6, tampilkan kartu ke pemain."
- dst.

Anggota 5 **memanggil fungsi-fungsi** dari anggota lain secara berurutan.

---

**Langkah 2 — Satu ronde = satu siklus**

Satu ronde dimainkan bertahap. Kartu meja dibuka sedikit demi sedikit:

| Fase | Kartu meja yang terlihat |
|------|--------------------------|
| PRE-FLOP | 0 kartu |
| FLOP | 3 kartu |
| TURN | 4 kartu |
| RIVER | 5 kartu |

Urutan satu ronde:

```
1. Buat deck (Anggota 1) — sekali di awal ronde
2. Bagi kartu ke pemain, CPU, dan meja (Anggota 2)
3. Untuk setiap fase (PRE-FLOP → FLOP → TURN → RIVER):
   a. Tampilkan kartu pemain & kartu meja sesuai fase (Anggota 6)
   b. Minta input pemain (Anggota 6):
      - Sebelum RIVER: Check / Fold
      - Di RIVER: Call / Fold
   c. Jika pemain Fold → CPU langsung menang, tampilkan semua kartu, ronde selesai
   d. Tentukan keputusan CPU: 85% Lanjut, 15% Fold
   e. Jika CPU Fold → pemain langsung menang, tampilkan semua kartu, ronde selesai
4. Jika sampai RIVER dan kedua pemain lanjut → showdown:
   a. Tampilkan 5 kartu meja lengkap (Anggota 6)
   b. Evaluasi 7 kartu pemain & CPU (Anggota 3)
   c. Bandingkan hasil (Anggota 4)
   d. Tampilkan hasil akhir (Anggota 6)
5. Tanya main lagi? (Anggota 6)
```

---

**Langkah 3 — Tentukan aksi CPU**

CPU tidak selalu Call. Di setiap fase ia memilih:
- **Lanjut** dengan peluang 85%
- **Fold** dengan peluang 15%

Jika CPU Fold, ronde berakhir dan pemain menang. Jika CPU Lanjut, ia dianggap Check (sebelum River) atau Call (di River).

---

**Langkah 4 — Pengulangan dengan kondisi**

Setelah satu ronde selesai, sistem bertanya apakah pemain ingin mengulang. Jika ya, ulangi seluruh siklus dari awal. Jika tidak, keluar dari perulangan dan program selesai.

> **Analogi**: seperti tombol "Main Lagi" di game. Selama pemain menekan "ya", game terus berjalan di dalam sebuah perulangan.

---

####  Ringkasan Tugas Anggota 5

| No | Tugas | Penjelasan Sederhana |
|----|-------|----------------------|
| 1 | Buat fungsi `jalankan_ronde()` | Berisi urutan semua fase |
| 2 | Panggil fungsi Anggota 1 | Untuk membuat deck |
| 3 | Panggil fungsi Anggota 2 | Untuk membagi kartu |
| 4 | Panggil fungsi Anggota 6 | Untuk tampil & input |
| 5 | Tangani pilihan Fold pemain | CPU langsung menang |
| 6 | Tentukan keputusan CPU | 85% Lanjut, 15% Fold |
| 7 | Tangani Fold CPU | Pemain langsung menang |
| 8 | Tangani Check/Call | Lanjut ke fase berikutnya atau showdown |
| 9 | Buat perulangan "main lagi" | Ulangi jika pemain mau |

---

#### 🔄 Alur Logika (Diagram)

```mermaid
flowchart TD
    A[Mulai Program] --> B[Perulangan Utama: main_lagi = True]
    B --> C[Panggil: buat_deck dari Anggota 1]
    C --> D[Panggil: bagi_kartu dari Anggota 2]
    D --> E[Perulangan Fase: PRE-FLOP → FLOP → TURN → RIVER]
    E --> F[Tampilkan kartu pemain & kartu meja sesuai fase]
    F --> G{Input Pemain?}
    G -- Fold --> H[CPU Menang langsung]
    G -- Check/Call --> I{Keputusan CPU\n85% Lanjut / 15% Fold}
    I -- Fold --> J[Pemain Menang langsung]
    I -- Lanjut --> K{Masih ada fase berikutnya?}
    K -- Ya --> E
    K -- Tidak / Showdown --> L[Tampilkan 5 kartu meja lengkap]
    L --> M[Panggil: evaluasi_kartu dari Anggota 3 untuk Pemain]
    M --> N[Panggil: evaluasi_kartu dari Anggota 3 untuk CPU]
    N --> O[Panggil: tentukan_pemenang dari Anggota 4]
    O --> P[Panggil: tampilkan_hasil dari Anggota 6]
    H --> H1[Tampilkan semua kartu]
    J --> J1[Tampilkan semua kartu]
    H1 --> Q[Panggil: tanya_main_lagi dari Anggota 6]
    J1 --> Q
    P --> Q
    Q --> R{Pemain ketik 'ya'?}
    R -- ya --> B
    R -- tidak --> S[Program Selesai]
```

---

---

### Anggota 6 — Antarmuka Terminal dan Input

**Apa yang harus dibuat?**
Menampilkan semua informasi ke layar terminal dan menerima input dari pemain.

---

#### 💡 Cara Berpikir

**Langkah 1 — Terminal adalah "layar" permainan**

Karena game ini berbasis teks, semua yang pemain lihat adalah **tulisan di terminal**. Anggota 6 bertanggung jawab atas semua tulisan yang muncul di layar.

---

**Langkah 2 — Cara menampilkan kartu**

Setiap kartu punya angka dan simbol. Tapi angka `11`, `12`, `13`, `14` tidak enak dibaca. Kita perlu **menerjemahkannya** ke nama yang lebih familiar:

| Angka | Tampilan |
|-------|----------|
| 11 | J (Jack) |
| 12 | Q (Queen) |
| 13 | K (King) |
| 14 | A (Ace) |
| 2–10 | Angkanya langsung |

Lalu gabungkan dengan simbol. Contoh: `(14, 'Hearts')` ditampilkan sebagai `A♥`.

Ada tiga fungsi tampilan kartu yang dipakai:
- `tampilkan_kartu_tangan(kartu)` → kartu pemain
- `tampilkan_kartu_meja(kartu)` → kartu komunitas yang sudah terbuka
- `tampilkan_kartu_cpu(kartu)` → kartu CPU, dipakai saat showdown atau saat ronde berakhir karena Fold

---

**Langkah 3 — Cara menerima input dengan validasi**

Pilihan yang boleh diketik pemain menyesuaikan fase:
- Sebelum River (PRE-FLOP, FLOP, TURN): **"Check"** atau **"Fold"**
- Di River: **"Call"** atau **"Fold"**

Jika pemain mengetik hal lain, sistem harus meminta ulang.

> **Analogi**: bayangkan ATM. Jika Anda memasukkan PIN yang salah, ATM tidak langsung menyerah — ia meminta Anda mencoba lagi.

Logikanya:
1. Tampilkan pertanyaan
2. Terima teks dari pemain
3. Periksa apakah teksnya valid
4. Jika tidak valid → kembali ke langkah 1
5. Jika valid → teruskan

Cara terbaik untuk ini adalah menggunakan **perulangan** yang terus berjalan sampai input valid diterima.

---

**Langkah 4 — Tampilkan hasil akhir dengan jelas**

Setelah pemenang ditentukan, tampilkan informasi lengkap:
- Kartu tangan pemain
- Kartu tangan CPU (baru terungkap saat showdown atau saat ronde berakhir karena Fold)
- Kombinasi masing-masing
- Nama pemenang

---

####  Ringkasan Tugas Anggota 6

| No | Tugas | Penjelasan Sederhana |
|----|-------|----------------------|
| 1 | Buat fungsi terjemahan kartu | Ubah angka 11-14 ke J, Q, K, A |
| 2 | Buat fungsi tampilkan kartu tangan | Cetak kartu pemain ke terminal |
| 3 | Buat fungsi tampilkan kartu meja | Cetak kartu komunitas yang terbuka (0/3/4/5 sesuai fase) |
| 4 | Buat fungsi tampilkan kartu CPU | Cetak kartu CPU saat showdown atau ronde berakhir |
| 5 | Buat fungsi minta input Check/Call/Fold | Validasi input sesuai fase |
| 6 | Buat fungsi tampilkan fold | Umumkan pemenang saat pemain memilih Fold |
| 7 | Buat fungsi tampilkan hasil akhir | Kartu CPU + kombinasi + pemenang |
| 8 | Buat fungsi tanya main lagi | Validasi input 'ya' atau 'tidak' |

---

#### 🔄 Alur Logika (Diagram)

```mermaid
flowchart TD
    A[Terima kartu_pemain, kartu_meja, kartu_cpu] --> B[Terjemahkan angka ke nama: J Q K A]
    B --> C[Cetak kartu tangan pemain ke terminal]
    C --> D[Cetak kartu meja yang terbuka sesuai fase]
    D --> E{Fase River?}
    E -- Tidak --> F[Tampilkan pilihan: Check atau Fold]
    E -- Ya --> G[Tampilkan pilihan: Call atau Fold]
    F --> H[Terima teks input dari pemain]
    G --> H
    H --> I{Input valid?}
    I -- Tidak --> H2[Tampilkan pesan: input tidak valid]
    H2 --> H
    I -- Ya --> J[Kembalikan pilihan ke Anggota 5]
    J --> K[Setelah ronde berakhir / showdown...]
    K --> L[Ungkap kartu CPU di terminal]
    L --> M[Cetak kombinasi pemain & CPU]
    M --> N[Cetak nama pemenang]
    N --> O[Tampilkan: Mau main lagi? ya/tidak]
    O --> P[Terima & validasi input]
    P --> Q{Input = 'ya' atau 'tidak'?}
    Q -- Tidak valid --> O
    Q -- Valid --> R[Kembalikan pilihan ke Anggota 5]
```

---

## 🔗 Cara Semua Bagian Menyatu (Integrasi)

Ini adalah bagian yang dikerjakan **Project Manager** — memastikan fungsi dari setiap anggota bisa saling "bicara":

```mermaid
flowchart LR
    A1["Anggota 1\nbuat_deck()"] --> A5
    A1 --> A2["Anggota 2\nbagi_kartu()"]
    A2 --> A5
    A2 --> A3["Anggota 3\nevaluasi_kartu()"]
    A3 --> A4["Anggota 4\ntentukan_pemenang()"]
    A4 --> A5
    A6["Anggota 6\ntampilkan_kartu_*()\nminta_input_keputusan()"] --> A5
    A5["Anggota 5\njalankan_ronde()\n[PENGENDALI UTAMA]"] --> A6
```

> **Catatan penting**: Anggota 5 adalah **pusat koordinasi**. Semua fungsi dari anggota lain dipanggil dari dalam fungsi milik Anggota 5.

---

## ✅ Konvensi Nama yang Disepakati Tim

Agar kode dari semua anggota bisa digabung tanpa konflik, sepakati nama fungsi berikut:

| Anggota | Nama Fungsi yang Harus Digunakan |
|---------|----------------------------------|
| Anggota 1 | `buat_deck()` |
| Anggota 2 | `bagi_kartu(deck)` |
| Anggota 3 | `evaluasi_kartu(tujuh_kartu)` |
| Anggota 4 | `tentukan_pemenang(hasil_pemain, hasil_cpu)` |
| Anggota 5 | `jalankan_ronde()`, `main()`, `minta_check_atau_fold()`, `minta_call_atau_fold()`, `keputusan_cpu_tahap()` |
| Anggota 6 | `tampilkan_kartu_tangan(kartu)`, `tampilkan_kartu_meja(kartu)`, `tampilkan_kartu_cpu(kartu)`, `minta_input_keputusan()`, `tampilkan_fold()`, `tampilkan_hasil(...)`, `tanya_main_lagi()` |

> **Catatan**: `minta_input_keputusan()` tetap tersedia di `Display.py`, tetapi `Controller.py` saat ini memakai prompt per fase (`minta_check_atau_fold()` dan `minta_call_atau_fold()`) agar pilihan Check/Call sesuai aturan permainan.

---

## 📦 Struktur File yang Direkomendasikan

```
poker_game/
│
├── Deck.py          ← Kode Anggota 1
├── Dealer.py        ← Kode Anggota 2
├── Evaluator.py     ← Kode Anggota 3
├── Winner.py        ← Kode Anggota 4
├── Controller.py    ← Kode Anggota 5
├── Display.py       ← Kode Anggota 6
└── Main.py          ← File utama (Project Manager)
```

---

> [!IMPORTANT]
> Setiap anggota **hanya mengerjakan file miliknya**. Jangan mengubah file milik anggota lain. Jika perlu menggunakan fungsi dari file lain, gunakan perintah `import`.

> [!TIP]
> Setelah setiap fungsi selesai ditulis, anggota bisa **menguji sendiri** fungsinya secara terpisah dengan membuat beberapa data contoh dan mencetak hasilnya ke terminal — sebelum digabungkan dengan anggota lain.
