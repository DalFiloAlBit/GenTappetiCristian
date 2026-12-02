import sys
import json
import re
from PIL import Image

def printMatrice(mat: list[list[int]]) -> None:
    #ciclo per scorrere la matrice
    for x in mat:
        for y in x:
            # Utilizzo i codici ANSII per impostare i colori del terminale
            # se il bit letto è 1 imposta il colore dei caratteri del terminale su bianco (\033[30m)
            if y==0: print("\033[30m", end="")
            # se il bit letto è 0 imposta il colore su nero (\033[37m)
            elif y==1: print("\033[36m", end="")
            # stampa il carattere "█" (\u2588) e poi resetta i colori del terminale (\033[0m)
            print("\u2588\033[0m", end="")
        print()# stampo riga vuota

def printMatriceBit(mat: list[list[int]]) -> None:
    #stampo la matrice con la mia formattazione per non usare quella di python meno leggibile
    for x in mat:
        for y in x:
            print(y, end="")
        print()

def renderImg(mat: list[list[int]], colors_dict: dict[int, tuple[int,int,int]]) -> Image.Image:
    length=len(mat)
    width=len(mat[0])
    new_img=Image.new("RGB", (width, length), "white")
    for x in range(width):
        for y in range(length):
            new_img.putpixel((x, y), colors_dict[mat[y][x]])
    return new_img

if __name__ == "__main__":
    ...
