from time import sleep

from func import *
from renderer import *
from rugFile import RugFile

rg=RugFile()
"""
GENERATORE DI PATTERN
questo file si occupa di combinare tutte le funzioni di pattern per generare una matrice di bit da
passare al renderer che la stamperà sul terminale a colori (b/n per ora)
qui risiederà (SECONDO LA MIA IDEA E STRUTTURA) tutta la logica per replicare un tappeto
<<<<<DA NOTARE>>>>>
la variabile x e y sono invertite
Normalmente nel piano cartesiano x indica l'asse orizzontale mentre y quello verticale, qui avviene il contrario
y indica l'asse orizzontale, x quello verticale
"""

#creiamo la matrice tramite funzioni esterne per poter modificare i singoli bit di essa
# (altrimenti dovremmo usare.append complicando il codice)
altezza=132
larghezza=62
matriceBit = build_matrice(altezza, larghezza, 0)


#creiamo il dizionario per convertire le cifre della matrice in colori RBG
colorDict = {
    0 : (255,185,69),
    1 : (172,93,122),
    2 : (120,26,74),
    3 : (111,13,64),
    4 : (90,115,57),
    5 : (184,174,160),
    6 : (48,110,148),
    8 : (255,255,255)
}

def main_mat(x: int,y: int):
    if x==0: return scacchiera(x, y, 2, [0,1])
    if x<5: return 0
    if x==6: return 3
    if x<8: return 1
    if x==8: return 0
    if x==10: return scacchiera(x, y, 2, [4,1])
    if x<12: return scacchiera(x, y, 2, [0,2])
    if x<16: return diagonali(x, -y//3, 9, [5,8,6,5,0,2,8,3,1])
    if x==17: return scacchiera(x, y, 2, [4,1])
    if x<19: return scacchiera(x, y, 2, [0,2])
    if x==19: return 0
    if x==21: return 3
    if x<23: return 1
    if x==23: return 0
    if x<31: return rombiConcentrici(x-27, (y-larghezza//2+1)//2, 6, [3,8,2,1,5,0])
    if x < 34: return strisceOblique(-x, (y-larghezza//2+1)//2, 6, [8,2,1,4,0,3])
    if x < 36: return strisceOblique(x, (y-larghezza//2+1)//2, 6, [4,0,3,8,2,1])
    if x<44: return rombiConcentrici(x-40, (y-larghezza//2+1)//2, 6, [3,8,2,1,5,0])
    if x==44: return 0
    if x==46: return 3
    if x<48: return 1
    if x==48: return 0
    if x==50: return scacchiera(x, y, 2, [4,1])
    if x<52: return scacchiera(x, y, 2, [0,2])
    if x<56: return diagonali(x, -y//3, 9, [5,8,6,5,0,2,8,3,1])
    if x==57: return scacchiera(x, y, 2, [4,1])
    if x<59: return scacchiera(x, y, 2, [0,2])
    if x==59: return 8
    if x<66: return strisceOblique((x-63), (y-larghezza//2+2)//4, 6, [1,2,0,6,8,5])
    return 0

#ciclo per scorrere la matrice dove x e y prendono i valori delle coordinate di ciascun pixel del tappeto
for x in range(0,altezza):
    for y in range(0,larghezza):
        if x<=(altezza-1)//2:
            matriceBit[x][y]= main_mat(x, y)
        else:
            matriceBit[x][y]= main_mat(altezza-x-1, larghezza-y-1)



printMatriceBit(matriceBit)
#printMatrice(matriceBit)
rg.rug_matrix=matriceBit
rg.color_dict=colorDict
rg.width=larghezza
rg.height=altezza
rg.write_file("rug1.rug")
renderImg(matriceBit, colorDict).save("output/out2.png")
renderPalette(colorDict).save("output/palette_codici.png")
