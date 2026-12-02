# controller.py - Kode Anggota 5
# Tugas: ngatur urutan jalannya game (kayak sutradara)

import random
from Deck import buat_deck 
from Dealer import bagi_kartu
from Evaluator import evaluasi_kartu
from Winner import tentukan_pemenang
from Display import (
    tampilkan_kartu_tangan,
    tampilkan_kartu_meja,
    tampilkan_kartu_cpu,
    tampilkan_fold,
    tampilkan_hasil,
    tanya_main_lagi
)


def minta_check_atau_fold():
    """Dipakai di Pre-flop, Flop, dan Turn."""
    while True:
        pilihan = input("Pilih aksi [1] Check  [2] Fold : ").strip().lower()

        if pilihan == "1" or pilihan == "check":
            return "Check"
        elif pilihan == "2" or pilihan == "fold":
            return "Fold"
        else:
            print("Input tidak valid, coba lagi.")


def minta_call_atau_fold():
    """Dipakai di River."""
    while True:
        pilihan = input("Pilih aksi [1] Call  [2] Fold : ").strip().lower()

        if pilihan == "1" or pilihan == "call":
            return "Call"
        elif pilihan == "2" or pilihan == "fold":
            return "Fold"
        else:
            print("Input tidak valid, coba lagi.")


def keputusan_cpu_tahap():
    """CPU melanjutkan (85%) atau Fold (15%). Tidak ada Bet."""
    return random.choices(["Lanjut", "Fold"], weights=[85, 15])[0]


def tampilkan_meja_lengkap(kartu_meja):
    tampilkan_kartu_meja(kartu_meja)


def tampilkan_semua_kartu(kartu_pemain, kartu_cpu, kartu_meja):
    """Dipakai saat ronde berakhir karena Fold."""
    print()
    print("=== SEMUA KARTU ===")
    tampilkan_kartu_tangan(kartu_pemain)
    tampilkan_kartu_cpu(kartu_cpu,)
    tampilkan_meja_lengkap(kartu_meja)


def jalankan_ronde():
    print()
    print("=" * 30)
    print("   RONDE BARU DIMULAI")
    print("=" * 30)

    # 1. bikin deck
    deck = buat_deck()

    # 2. bagi kartu
    kartu_pemain, kartu_cpu, kartu_meja = bagi_kartu(deck)

    # 3. tahapan permainan: (nama tahap, jumlah kartu meja yang dibuka)
    tahap_game = [
        ("PRE-FLOP", 0),
        ("FLOP", 3),
        ("TURN", 4),
        ("RIVER", 5),
    ]

    for nama_tahap, jumlah_kartu in tahap_game:
        print()
        print(f"--- {nama_tahap} ---")

        tampilkan_kartu_tangan(kartu_pemain)
        if jumlah_kartu > 0:
            tampilkan_kartu_meja(kartu_meja[:jumlah_kartu])
        else:
            print("Belum ada kartu di meja.")
        print()

        # 4. keputusan pemain: Check sampai Turn, Call di River
        if nama_tahap == "RIVER":
            keputusan_pemain = minta_call_atau_fold()
        else:
            keputusan_pemain = minta_check_atau_fold()

        if keputusan_pemain == "Fold":
            tampilkan_fold()
            tampilkan_semua_kartu(kartu_pemain, kartu_cpu, kartu_meja)
            return

        # 5. keputusan CPU
        keputusan_cpu = keputusan_cpu_tahap()
        if keputusan_cpu == "Fold":
            print("CPU Fold, kamu menang!")
            tampilkan_semua_kartu(kartu_pemain, kartu_cpu, kartu_meja)
            return

        if nama_tahap == "RIVER":
            print("CPU: Call")
        else:
            print("CPU: Check")

    # 6. showdown: kartu meja lengkap, lalu hasil (kartu pemain & CPU)
    print()
    print("--- SHOWDOWN ---")
    tampilkan_meja_lengkap(kartu_meja)
    print()

    tujuh_kartu_pemain = kartu_pemain + kartu_meja
    tujuh_kartu_cpu = kartu_cpu + kartu_meja

    hasil_pemain = evaluasi_kartu(tujuh_kartu_pemain)
    hasil_cpu = evaluasi_kartu(tujuh_kartu_cpu)

    pemenang = tentukan_pemenang(hasil_pemain, hasil_cpu)

    # 7. tampilkan hasil
    tampilkan_hasil(kartu_pemain, kartu_cpu, hasil_pemain, hasil_cpu, pemenang)


def main():
    print("Selamat datang di Game Poker Sederhana!")

    main_lagi = True
    while main_lagi:
        jalankan_ronde()
        print()
        main_lagi = tanya_main_lagi()

    print("Terima kasih sudah bermain!")
