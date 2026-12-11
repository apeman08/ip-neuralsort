import math

a = input("Zahl: ")
try:
    a = int(a)
except:
    print("Bitte gib eine richtige Ganzzahl ein!")
    exit()

teiler_liste = []
copy = a
i = 1
for i in range(1, math.isqrt(a) + 1):
    if a % i == 0:
        teiler_liste.append(i)
    else:
        if i != a // i:
            teiler_liste.append(a//i)
    i += 1

print(teiler_liste)