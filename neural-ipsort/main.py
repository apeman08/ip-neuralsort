from lib import Data, Neuron
import time

start = time.perf_counter()

f = open("Zimmermann_Henry.txt")
lines = f.readlines()
f.close()

gesamt = 0
mask_found = False
mask_list = []
line_constructor = []

data = Data(100)

def logicAnd(a, b):
    neuron = Neuron()
    security_int = 0
    security_threashold = 6
    l = []
    for i in range(10):
        dataset = data.generate_data()
        for index, item in enumerate(dataset):
            neuron.and_logic(item.get("input")[0], item.get("input")[1], item.get("expected"))
        if neuron.get_percentage() == 100:
            security_int += 1
        if security_int == security_threashold:
            break
    for index, char in enumerate(a):
        try:
            char = int(char)
        except:
            print("Liste nicht verwendbar")
            exit()
        c = neuron.predict(char, int(b[index]))
        l.append(c)
    ergebnis = "".join(map(str,l))
    return str(ergebnis)
'''

def logicAnd(b1, b2):
    l = []
    for index, char in enumerate(b1):
        try:
            char = int(char)
            char2 = int(b2[index])
        except:
            print("Liste nicht verwendbar")
        if char == 1:
            if char2 == 1:
                l.append(1)
            else:
                l.append(0)
        else:
            l.append(0)
    ergebnis = "".join(map(str,l))
    return str(ergebnis)
'''
    
def binaryToDecimal(b):
    try:
        b = int(b)
    except:
        return 0
    d, p = 0, 0
    while b:
        d += (b % 10) * (2 ** p)
        b //= 10
        p += 1
    return d

def dec2bin(d):
    n = d
    b = ""
    while n > 0:
        b = str(n % 2) + b
        n //= 2
    if b == "":
        return "00000000"
    else:
        return b.zfill(8)

# Erkennt die Kurzformen der Subnetzmasken und zieht sie aus der liste
for line in lines:
    for char in line:
        if mask_found == True:
            line_constructor.append(char.rstrip())

        if char == "/":
            mask_found = True

        if char == " ":
            mask_found = False
            mask_list.append("".join(line_constructor))
            line_constructor = []



# Entfernt leere Strings aus der Liste
mask_list = [x for x in mask_list if x.strip()]

print(mask_list)
full_masks = []

# Konvertiert die Kurzformen zu den ausgeschrieben Oktetten
for i in mask_list:
    oktett = 0
    num = int(i)

    # Mir ist erst nachher aufgefallen dass das eigentlich nur ein Division mit rest ist. Deshalb ist die Schleife eigentlich unfassbar sinnlos.
    while True:
        sec_num = num - 8
        if sec_num > 0:
            num = sec_num
            oktett += 1
        elif sec_num < 0:
            break
        else:
            num = sec_num
            oktett += 1
            break
    
    print(num)
    print(oktett)

    long_constructor = []
    bin_constructor = []
    while oktett >0:
        long_constructor.append(255)
        oktett = oktett - 1
    print(long_constructor) 

    for i in range(8):
        if num <= 0:
            bin_constructor.append("0")
        else:
            bin_constructor.append("1")
        num = num - 1
    print("".join(bin_constructor))
    t = binaryToDecimal("".join(bin_constructor))
    
    long_constructor.append(t)

    while len(long_constructor) <= 3:
        long_constructor.append(0)
    
    print(long_constructor)
    full_masks.append(long_constructor)

    long_constructor = []

print(full_masks)

index_upper = 0
index_lower = 0

# Kovertiert die Netzwerkmasken liste in Binär zeichen

for i in full_masks:
    for okt in i:
        b2 = dec2bin(okt)
        full_masks[index_upper][index_lower] = b2
        index_lower += 1
    
    full_masks[index_upper] = "".join(full_masks[index_upper])
    index_upper += 1
    index_lower = 0

print(full_masks)
index = 0

for line_index, line in enumerate(lines):
    print(line)

netzwerk_lookup = {}
test_adressen = {}
# Splittet die liste in ihre zeilen
for item in lines:
    lines[index] = item.split()
    index += 1

# Öffnet die vergleichs ip liste und verwandelt alle Adressen in binär
for line_index, item in enumerate(lines):
    temp = []
    # Holt alles außer die erste stelle
    for tem in item[1:]:
        print(f"Line {line_index}: {tem}")
        cut = tem.split(".")
        for okt_index, num in enumerate(cut):
            cut[okt_index] = dec2bin(int(num))
        print("".join(cut))
        temp.append("".join(cut))
        #test_adressen[line_index] = "".join(cut)
    test_adressen[line_index] = temp

    # Holt sich die ersten IP's jeder zeile, convertiert sie in binär und läd sie mit der Zeilenummer in ein Dictionary und
    for tem in item[:1]:
        # entfernt mit .split die netzwerkmaske
        stripped = tem.split("/", 1)[0]
        cut = stripped.split(".")
        for okt_index, num in enumerate(cut):
            cut[okt_index] = dec2bin(int(num))
        cut = "".join(cut)
        netzwerk_lookup[line_index] = cut

print(lines)
print(netzwerk_lookup)

pruefsummen = []
# Führt die Logische AND operation zwischen erster IP und Netzmaske durch

for index, ip in enumerate(full_masks):
    a = logicAnd(ip, netzwerk_lookup[index])
    pruefsummen.append(a)

# Finale Berechnungen

# Netzwerk oder host Adressen erkennen

print(test_adressen)
# Funktion Enumeriert über test_adressen, entfernt die Netzwerk bits und testet ob es sich um eine Netz oder Broadcast adresse handelt.
# Entfernt anschließend solche adressen
del_cnt = 0
for mask_index, mask in enumerate(full_masks):
    hc = 0
    for char in mask:
        if char == "1":
            hc += 1
    for host_index, host in enumerate(test_adressen[mask_index]):
        print(hc)
        i = 0
        temp_slice = host[hc:]
        print(temp_slice)
        if "1" not in temp_slice:
            print("Netzwerkadresse")
            del test_adressen[mask_index][host_index]
            del_cnt += 1
        elif "0" not in temp_slice:
            print("Broadcast-Adresse")
            del test_adressen[mask_index][host_index]
            del_cnt += 1
        else:
            print("host")

print(f"Es wurden {del_cnt} adressen entfernt!")

zu_testen = test_adressen
print(pruefsummen)

# Verknüpft die test adressen mit dem Logischen and mit den Masken.
for index, (key, wert) in enumerate(test_adressen.items()):
    print(wert)
    for i in range(len(wert)):
        a = logicAnd(wert[i], full_masks[index])
        if a == pruefsummen[index]:
            gesamt += 1

print(f"Die Gesamtzahl der Host-Adressen beträgt {gesamt}!")
# Endlich ist es vorbei

end = time.perf_counter()
print(f"Runtime: {end -start}")
