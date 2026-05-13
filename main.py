import re

def ajratib_ol(satr):
    return re.findall(r'\d+', satr)

satr = input("Istalgan satrni kiriting: ")
raqamlar = ajratib_ol(satr)
print(raqamlar)
