from renderer import renderImg
def parse_size_from_line(line: str) -> tuple[int, int]:
    size = line.split(";")
    width = int(size[0])
    height = int(size[1])
    return width, height

def parse_color_dict_from_line(line: str) -> dict[int, tuple[int, int, int]]:
    items=line.split(";")
    c_dict: dict[int, tuple[int, int, int]] = {}
    items.pop(-1)
    for x in items:
        k=x.split(":")[0]
        tup=x.split(":")[1]
        c_dict[int(k)] = tuple([int(i) for i in tup.strip("()").split(",")])
    return c_dict

def parse_matrix_from_line(line: str, w: int, h:int) -> list[list[int]]:
    chars = list(line)
    mtrx=[]
    for i in range(h):
        _line=[]
        for j in range(w):
            _line.append(int(chars[j+i*w]))
        mtrx.append(_line)
    return mtrx

class RugFile:
    def __init__(self):
        self.width:int = 0
        self.height:int = 0
        self.color_dict: dict[int, tuple[int, int, int]] = {}
        self.rug_matrix: list[list[int]] = []

    def write_file(self, file_path:str):
        with open(file_path, 'w') as f:
            f.write("!RUGFILEBYCRIS\n")
            f.write(str(self.width)+";")
            f.write(str(self.height)+"\n")
            for k,v in self.color_dict.items():
                f.write(str(k)+":"+str(v)+";")
            f.write("\n")
            for r in self.rug_matrix:
                for x in r:
                    f.write(str(x))

    def read_file(self, file_path:str):
        with open(file_path, 'r') as f:
            lines=f.readlines()
        if lines[0]!="!RUGFILEBYCRIS\n":
            raise Exception(f"Error while reading {file_path}: Wrong file header")
        self.width, self.height = parse_size_from_line(lines[1])
        self.color_dict = parse_color_dict_from_line(lines[2])
        self.rug_matrix = parse_matrix_from_line(lines[3], self.width, self.height)


    def render_img(self):
        return renderImg(self.rug_matrix, self.color_dict)

def main():
    rg=RugFile()
    rg.read_file("rug1.rug")
    rg.render_img().save("rug.png")

if __name__ == "__main__":
    main()