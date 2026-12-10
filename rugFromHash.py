import inspect
import zlib

import func
import random
import patternApplyer
from patternApplyer import Pattern, PatternBuilder
from renderer import renderImg


def get_n_digit(seed: int, n: int) -> int:
    digits = str(abs(seed))
    return int(digits[-(n % len(digits)) - 1])+1


def xor_mask(data: bytes, key) -> bytes:
    mask = random.Random(key).randbytes(len(data))
    return bytes(a ^ b for a, b in zip(data, mask))

def somma_cifre(x: int) -> int:
    return sum(int(c) for c in str(abs(x)))

def gen_seed(s: str) -> int:
    dati=b'\x01' + s.encode("utf-8")
    return int.from_bytes(xor_mask(dati, ">:3 heheh"), 'big')

def reverse_seed(b: int) -> str:
    n = (b.bit_length() + 7) // 8 or 1
    dati=xor_mask(b.to_bytes(n, "big"), ">:3 heheh")[1:]
    return dati.decode("utf-8")


patternUsabili = [
    f for _, f in inspect.getmembers(func, inspect.isfunction)
    if f.__module__ == func.__name__
]
patternUsabili.remove(func.build_matrice)


def genTappeto(seed: int):
    mat= patternApplyer.Mat()
    for _n in range(0, int(somma_cifre(seed)/10)):
        n=7*_n
        mat.functions.append(PatternBuilder(Pattern, patternUsabili[get_n_digit(seed,n+1)%len(patternUsabili)])
                             #.offsets((get_n_digit(seed, n+3), get_n_digit(seed, n+4)))
                             .weights((get_n_digit(seed, n+5)/10, get_n_digit(seed, n+6)/10))
                             .args(get_n_digit(seed, n+7)%7+1)
                             .repeats(get_n_digit(seed, n+2))
        )
        altezza=0
        larghezza=somma_cifre(seed)//2
        for i in mat.functions:
            altezza+=i.repeats

    return (mat, altezza, larghezza)

def main() -> None:
    s_ = gen_seed("Sara Patteri")
    print(s_)

    print(reverse_seed(s_))
    _mat, altezza, larghezza = genTappeto(s_)

    print(altezza, larghezza)

    matriceBit = func.build_matrice(altezza*2, larghezza)
    for x in range(0, altezza*2):
        for y in range(0, larghezza):
            if x <= (altezza - 1):
                matriceBit[x][y] = _mat.calcPixel(x, y)
            else:
                matriceBit[x][y] = matriceBit[altezza * 2 - x - 1][larghezza - y - 1]

    colorDict = {
        0: (255, 185, 69),
        1: (172, 93, 122),
        2: (120, 26, 74),
        3: (111, 13, 64),
        4: (90, 115, 57),
        5: (184, 174, 160),
        6: (48, 110, 148),
        7: (68,82,34),
        8: (255, 255, 255),
    }
    renderImg(matriceBit, colorDict).save("testGen.png")


if __name__ == "__main__":
    main()