import sys
import json
import re
from PIL import Image, ImageDraw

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

def renderPalette(colors_dict: dict[int, tuple[int, int, int]], columns: int = 4) -> Image.Image:
    if not colors_dict:
        raise ValueError("La palette deve contenere almeno un colore")
    if columns < 1:
        raise ValueError("Il numero di colonne deve essere positivo")

    cell_width = 180
    cell_height = 72
    swatch_height = 48
    entries = sorted(colors_dict.items())
    rows = (len(entries) + columns - 1) // columns
    palette = Image.new("RGB", (columns * cell_width, rows * cell_height), "white")
    draw = ImageDraw.Draw(palette)

    for index, (code, color) in enumerate(entries):
        x = (index % columns) * cell_width
        y = (index // columns) * cell_height
        draw.rectangle((x, y, x + cell_width - 1, y + swatch_height - 1), fill=color, outline=(120, 120, 120))
        draw.text((x + 5, y + swatch_height + 4), f"Codice {code}: {color}", fill="black")

    return palette

if __name__ == "__main__":
    ...
