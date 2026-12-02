# Panduan Praktis Git & GitHub: Tim Game Poker Terminal

> Panduan ini dirancang khusus untuk **tim pemula** yang belum pernah menggunakan Git/GitHub sebelumnya.
> Berisi panduan peran **Project Manager (Setup & Review)** dan panduan untuk **Anggota Tim (Mengerjakan & Mengirim Kode)**.

---

## 💡 Konsep Git & GitHub dalam Bahasa Sehari-hari

Sebelum masuk ke teknis, pahami 4 konsep dasar ini:

| Istilah | Analogi Dunia Nyata | Fungsi di Proyek |
| :--- | :--- | :--- |
| **Repository (Repo)** | Lemari berkas / Google Drive tim | Tempat menyimpan seluruh file proyek di internet. |
| **Branch** | Kertas contekan / lembar kerja pribadi | Ruang kerja terpisah agar anggota bisa menulis kodenya tanpa merusak file utama. |
| **Commit & Push** | "Save" & "Upload" | Menyimpan riwayat perubahan di laptop lalu mengunggahnya ke GitHub. |
| **Pull Request (PR)** | Surat setor tugas ke PM | Anggota melapor: *"Tugas saya sudah selesai di lembar kerja saya, tolong dicek dan digabung ke berkas utama."* |

---

## 🛠️ Pilihan Alat: Rekomendasi untuk Pemula

Karena tim baru pertama kali belajar Git, ada dua pilihan antarmuka:

1. **GitHub Desktop (SANGAT DIREKOMENDASIKAN UNTUK PEMULA)**  
   Aplikasi dengan tombol visual (GUI) klik mouse, tidak perlu mengetik perintah terminal yang rawan salah ketik.  
   👉 Unduh di: [desktop.github.com](https://desktop.github.com)
2. **Git Bash / Terminal (CLI)**  
   Cara tradisional dengan mengetik perintah perintah di terminal. Cocok bagi yang ingin langsung belajar perintah standar industri.

*Panduan di bawah menyediakan instruksi untuk kedua opsi tersebut.*

---

## 👷 BAGIAN 1: Panduan untuk Anggota Tim (1 s/d 6)

> Bagikan bagian ini ke grup WhatsApp / Discord tim Anda!

Setiap anggota tim wajib mengikuti 5 langkah berikut secara berurutan:

```mermaid
flowchart LR
    L1[1. Clone Repo] --> L2[2. Buat Branch Baru]
    L2 --> L3[3. Tulis Kode di Filenya]
    L3 --> L4[4. Commit & Push]
    L4 --> L5[5. Buka Pull Request]
```

---

### Langkah 1: Gandakan Proyek ke Laptop (Clone)

#### Opsi A — Pakai GitHub Desktop (Mudah):
1. Buka aplikasi **GitHub Desktop** lalu login.
2. Klik menu **File** → **Clone Repository...**
3. Pilih repository `poker-terminal` milik tim, pilih folder penyimpanan di laptop, lalu klik **Clone**.

#### Opsi B — Pakai Terminal / Git Bash:
1. Buka Git Bash di folder yang diinginkan di laptop Anda.
2. Ketik perintah:
   ```bash
   git clone https://github.com/rahulaminu/poker-terminal.git
   cd poker-terminal
   ```

---

### Langkah 2: Buat Branch Baru (Dilarang koding di `main`!)

Setiap anggota memiliki nama branch masing-masing:
- Anggota 1 (`deck.py`): `feat/deck`
- Anggota 2 (`dealer.py`): `feat/dealer`
- Anggota 3 (`evaluator.py`): `feat/evaluator`
- Anggota 4 (`winner.py`): `feat/winner`
- Anggota 5 (`controller.py`): `feat/controller`
- Anggota 6 (`display.py`): `feat/display`

#### Opsi A — Pakai GitHub Desktop:
1. Klik dropdown **Current Branch** di bagian atas (sedang terpilih `main`).
2. Klik tombol **New Branch**.
3. Ketik nama branch Anda (contoh: `feat/deck`).
4. Klik **Create Branch**.
5. Klik tombol **Publish branch** di sebelah kanan atas.

#### Opsi B — Pakai Terminal:
```bash
git checkout -b feat/deck
```

---

### Langkah 3: Tulis Kode File Anda

1. Buka folder proyek menggunakan kode editor (VS Code, PyCharm, atau Notepad++).
2. **Hanya buat/edit file bagian Anda sendiri**:
   - Anggota 1 buat: `deck.py`
   - Anggota 2 buat: `dealer.py`
   - Anggota 3 buat: `evaluator.py`
   - Anggota 4 buat: `winner.py`
   - Anggota 5 buat: `controller.py`
   - Anggota 6 buat: `display.py`
3. Tulis kode sesuai logika di `plan.md` dan pastikan nama fungsi tidak diubah.
4. Simpan file (`Ctrl + S`).

---

### Langkah 4: Simpan dan Upload Perubahan (Commit & Push)

#### Opsi A — Pakai GitHub Desktop:
1. Buka kembali GitHub Desktop. Anda akan melihat file Anda muncul di sisi kiri.
2. Di pojok kiri bawah, pada kolom judul ketik ringkasan pekerjaan, contoh: `Menyelesaikan fungsi buat_deck`.
3. Klik tombol biru **Commit to feature/deck**.
4. Klik tombol **Push origin** di bagian atas.

#### Opsi B — Pakai Terminal:
```bash
git add .
git commit -m "Menyelesaikan fungsi buat_deck"
git push origin feature/deck
```

---

### Langkah 5: Buka Pull Request (PR) ke PM

Setelah berhasil Push, saatnya menyetorkan tugas ke PM:
1. Buka halaman repo di browser GitHub.
2. Di bagian atas biasanya akan muncul banner kuning bertuliskan:  
   *"feature/deck had recent pushes... Compare & pull request"*.
3. Klik tombol hijau **Compare & pull request**.
4. Beri judul PR, misalnya: `Selesai pembuatan deck.py - Anggota 1`.
5. Di kolom deskripsi, tulis keterangan singkat:
   - *"Fungsi buat_deck() sudah diuji mandiri, mengembalikan 52 kartu teracak."*
6. Klik tombol hijau **Create pull request**.
7. Kirim pesan ke PM: *"Halo PM, Pull Request dari saya sudah siap direview!"*

---

## 🔄 Cara Anggota Mengambil Update Terbaru dari `main`

Ketika Anggota 1 sudah di-merge ke `main`, bagaimana cara Anggota 2 mendapatkan file `deck.py` tersebut di laptopnya?

#### Opsi A — Pakai GitHub Desktop:
1. Ganti **Current Branch** kembali ke `main`.
2. Klik tombol **Fetch origin** lalu klik **Pull origin**.
3. Sekarang file terbaru dari teman sudah ada di laptop Anda!

#### Opsi B — Pakai Terminal:
```bash
git checkout main
git pull origin main
```

---

## 🛑 Aturan Emas Tim (Golden Rules)

1. **JANGAN PERNAH** langsung commit ke branch `main`. Selalu gunakan branch `feature/...`.
2. **JANGAN MENYENTUH** file milik anggota lain kecuali sudah koordinasi dengan PM.
3. Jika bingung atau muncul pesan error merah yang tidak dimengerti, **JANGAN PANIK** dan jangan asal hapus folder — screenshot dan tanyakan ke PM terlebih dahulu!
