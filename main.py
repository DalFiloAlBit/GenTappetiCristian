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
altezza=57
larghezza=61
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
    if x<16: return diagonali(x//2, -y//2, 9, [5,8,6,5,0,2,8,3,1])
    if x==17: return scacchiera(x, y, 2, [4,1])
    if x<19: return scacchiera(x, y, 2, [0,2])
    if x==19: return 0
    if x==21: return 3
    if x<23: return 1
    if x==23: return 0
    if x<27 and y<larghezza/2: return diagonali(x, (y-5)//3, 6, [3,8,2,1,5,0])
    if x<27 and y>larghezza/2: return diagonali(-x, (y+16)//3, 6, [0,5,1,2,8,3])
    if x<30 and y<larghezza/2: return diagonali(-x, (y+10)//3, 6, [3,8,2,1,5,0])
    if x<30 and y>larghezza/2: return diagonali(x, (y+1)//3, 6, [0,5,1,2,8,3])

    return 0


#ciclo per scorrere la matrice dove x e y prendono i valori delle coordinate di ciascun pixel del tappeto
for x in range(0,altezza):
    for y in range(0,larghezza):
        matriceBit[x][y]= main_mat(x, y)



printMatriceBit(matriceBit)
printMatrice(matriceBit)
rg.rug_matrix=matriceBit
rg.color_dict=colorDict
rg.width=larghezza
rg.height=altezza
rg.write_file("rug1.rug")
renderImg(matriceBit, colorDict).save("output/palette.png")
sleep(2)
