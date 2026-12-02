import Deck as anggota_1                      
                                              
                                              
def bagi_kartu(deck):                         
    kartu_pemain = []                         
    kartu_cpu = []                            
    kartu_meja = []                           
                                              
                                              
    for _ in range(2):                        
        kartu_pemain.append(deck.pop())       
                                              
                                              
    for _ in range(2):                        
        kartu_cpu.append(deck.pop())          
                                              
                                              
    for _ in range(5):                        
        kartu_meja.append(deck.pop())         
                                              
                                              
    return kartu_pemain, kartu_cpu, kartu_meja
                                              
                                              