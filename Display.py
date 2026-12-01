SIMBOL = {"Spades": "♠", "Hearts": "♥", "Diamonds": "♦", "Clubs": "♣"}


def terjemahkan_kartu(kartu):
    angka = kartu[0]
    simbol = kartu[1]

    if angka == 11:
        teks_angka = "J"
    elif angka == 12:
        teks_angka = "Q"
    elif angka == 13:
        teks_angka = "K"
    elif angka == 14:
        teks_angka = "A"
    else:
        teks_angka = str(angka)

    return teks_angka + SIMBOL[simbol]


def kartu_jadi_teks(daftar_kartu):
    hasil = []
    for kartu in daftar_kartu:
        hasil.append(terjemahkan_kartu(kartu))
    return "  ".join(hasil)


def tampilkan_kartu_tangan(kartu):
    print("Kartu kamu :", kartu_jadi_teks(kartu))


def tampilkan_kartu_meja(kartu):
    print("Kartu meja :", kartu_jadi_teks(kartu))


def tampilkan_kartu_cpu(kartu):
    print("Kartu CPU  :", kartu_jadi_teks(kartu))


def minta_input_keputusan():
    # ulang terus sampai input-nya valid
    while True:
        jawaban = input("Pilih (Call / Fold): ")
        jawaban = jawaban.strip().lower()

        if jawaban == "call":
            return "Call"
        elif jawaban == "fold":
            return "Fold"
        else:
            print("Input tidak valid, ketik Call atau Fold!")


def tampilkan_fold():
    print()
    print("Kamu memilih Fold.")
    print("Pemenang: CPU (menang otomatis)")


def tampilkan_hasil(kartu_pemain, kartu_cpu, hasil_pemain, hasil_cpu, pemenang):
    print()
    print("=== HASIL AKHIR ===")
    print("Kartu kamu :", kartu_jadi_teks(kartu_pemain))
    print("Kartu CPU  :", kartu_jadi_teks(kartu_cpu))
    print("Kombinasi kamu :", hasil_pemain["kombinasi"])
    print("Kombinasi CPU  :", hasil_cpu["kombinasi"])
    print()

    if pemenang == "Seri":
        print("Hasilnya SERI!")
    else:
        print("Pemenang:", pemenang)


def tanya_main_lagi():
    while True:
        jawaban = input("Mau main lagi? (ya/tidak): ")
        jawaban = jawaban.strip().lower()

        if jawaban == "ya":
            return True
        elif jawaban == "tidak":
            return False
        else:
            print("Ketik 'ya' atau 'tidak'.")
