def build_matrice(height: int, width: int , default_val: int =0) -> list[list[int]]:
    mm=[]
    for i in range(height):
        rig=[]
        for j in range(width):
            rig.append(default_val)
        mm.append(rig)
    return mm

def scacchiera(x: int, y: int, colors: int, color_code_list: list[int] = None) -> int:
    if color_code_list is None:
        return (x + y) % colors
    return color_code_list[(x + y) % colors]

def righe(x: int, y: int, colors: int, color_code_list: list[int] = None) -> int:
    if color_code_list is None:
        return x % colors
    return color_code_list[x % colors]

def colonne(x: int, y: int, colors: int, color_code_list: list[int] = None) -> int:
    if color_code_list is None:
        return y % colors
    return color_code_list[y % colors]

def diagonali(x: int, y: int, colors: int, color_code_list: list[int] = None) -> int:
    if color_code_list is None:
        return ((x + y) // 2) % colors
    return color_code_list[((x + y) // 2) % colors]
    #pattern della scacchiera solo che divido la somma per 2 per dare diagonali piu spesse
def solid(x: int, y: int, colors: int, color_code_list: list[int] = None) -> int:
    if color_code_list is None:
        return colors            # "uno 4;" -> colore 4
    return color_code_list[0]    # "uno 1 4;" -> colore 4 (stessa forma delle altre)
