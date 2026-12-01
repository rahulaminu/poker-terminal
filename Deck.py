import random

def buat_deck(): 

    daftar_simbol = ['Spades', 'Diamonds', 'Hearts', 'Clubs']

    daftar_angka  = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

    deck = []

    for simbol in daftar_simbol:
        for angka in daftar_angka:
            kartu = (angka, simbol)
            deck.append(kartu)

    random.shuffle(deck)

    return(deck)
