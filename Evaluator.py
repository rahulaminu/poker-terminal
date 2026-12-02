from collections import Counter

HAND_RANKS = {
    "High Card": 1,
    "One Pair": 2,
    "Two Pair": 3
}

def evaluasi_kartu(tujuh_kartu):
    """
    Evaluasi 7 kartu (2 kartu tangan + 5 kartu meja) menggunakan frekuensi
    khusus untuk High Card, One Pair, dan Two Pair.
    """
    values = [kartu[0] for kartu in tujuh_kartu]
    
    # Hitung frekuensi kemunculan setiap nilai dari total 7 kartu
    counts = Counter(values)
    freqs = sorted(counts.values(), reverse=True)

    # Klasifikasi berdasarkan dua frekuensi tertinggi
    if freqs[0] >= 2 and freqs[1] >= 2:
        hand_type = "Two Pair"
    elif freqs[0] >= 2:
        hand_type = "One Pair"
    else:
        hand_type = "High Card"

    return {
        "kombinasi": hand_type,
        "level_peringkat": HAND_RANKS[hand_type]
    }


