# Winner.py - Kode Anggota 4
# Tugas: membandingkan hasil pemain dan CPU, lalu menentukan siapa yang menang

def tentukan_pemenang(hasil_pemain, hasil_cpu):
    # Ambil level kekuatan kombinasi dari hasil Evaluator
    level_pemain = hasil_pemain["level_peringkat"]
    level_cpu = hasil_cpu["level_peringkat"]

    # Bandingkan level kombinasi terlebih dahulu
    if level_pemain > level_cpu:
        return "Pemain"
    elif level_cpu > level_pemain:
        return "CPU"
    else:
        # Level sama, ambil nilai pembanding (angka pair dan kartu sisa tertinggi)
        nilai_pembanding_pemain = hasil_pemain.get("nilai_pembanding", [])
        nilai_pembanding_cpu = hasil_cpu.get("nilai_pembanding", [])

        # Python membandingkan list dari elemen pertama, lalu elemen berikutnya
        if nilai_pembanding_pemain > nilai_pembanding_cpu:
            return "Pemain"
        elif nilai_pembanding_cpu > nilai_pembanding_pemain:
            return "CPU"
        else:
            # Semua nilai pembanding sama persis
            return "Seri"
