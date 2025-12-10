num = int(input("Podaj liczbę kolumn/wierszy: "))
width = len(str(num * num)) + 1  

print(" " * width)
for i in range(1, num + 1):
    spaces = width - len(str(i))
    print(" " * spaces + str(i))

print(" " * width + "-" * (width * num))

for f in range(1, num + 1):
    spaces = width - len(str(f))
    print(" " * (spaces - 1) + str(f) + " |")

for c in range(1, num + 1):
    val = str(f * c)
    spaces = width - len(val)
    print(" " * spaces + val)
