import random
import string

#ANDMETE JUHUSLIK GENEREERIMINE
def genereeri_juhuslikult(inimesed, palgad):
    kogus = random.randint(5, 15)
    for _ in range(kogus):
        nimi = "".join(random.choices(string.ascii_uppercase, k=random.randint(2, 3)))
        palk = random.randint(500, 3000)
        inimesed.append(nimi)
        palgad.append(palk)
    print("Juhuslikud andmed lisatud:")
    kuva_andmed(inimesed, palgad)


#ABIFUNKTSIOON
def kuva_andmed(inimesed, palgad):
    for i in range(len(inimesed)):
        print(f"{inimesed[i]} - {palgad[i]} €")


#1
def lisa_andmeid(inimesed, palgad):
    n = int(input("Mitu inimest lisada? "))
    for _ in range(n):
        inimesed.append(input("Nimi: "))
        palgad.append(int(input("Palk: ")))


#2
def kustuta_andmeid(inimesed, palgad):
    nimi = input("Sisesta kustutatav nimi: ")
    while nimi in inimesed:
        i = inimesed.index(nimi)
        inimesed.pop(i)
        palgad.pop(i)


#3
def suurim_palk(inimesed, palgad):
    m = max(palgad)
    for i in range(len(palgad)):
        if palgad[i] == m:
            print(inimesed[i], m)

#4
def vaikseim_palk(inimesed, palgad):
    m = min(palgad)
    for i in range(len(palgad)):
        if palgad[i] == m:
            print(inimesed[i], m)


#5
def jarjesta_palgad(inimesed, palgad):
    suund = input("1-kasvav, 2-kahanev: ")
    koos = list(zip(palgad, inimesed))
    koos.sort(reverse=(suund == "2"))
    palgad[:], inimesed[:] = zip(*koos)
    kuva_andmed(inimesed, palgad)


#6
def vordsed_palgad(inimesed, palgad):
    for palk in set(palgad):
        nimed = [inimesed[i] for i in range(len(palgad)) if palgad[i] == palk]
        if len(nimed) > 1:
            print(palk, nimed)


#7
def palga_otsing(inimesed, palgad):
    nimi = input("Nimi: ")
    for i in range(len(inimesed)):
        if inimesed[i] == nimi:
            print(palgad[i])
