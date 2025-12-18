import palga_funktsioonid as pf

inimesed = ["A","B","C","D","E","F"]
palgad = [1000,1200,2500,800,750,1200]

while True:
    print("""
1 Lisa
2 Kustuta
3 Suurim
4 Väikseim
5 Järjesta
6 Võrdsed
7 Otsi nime järgi
""")

    v = input("Valik: ")

    if v == "0": break
    elif v == "1": pf.lisa_andmeid(inimesed, palgad)
    elif v == "2": pf.kustuta_andmeid(inimesed, palgad)
    elif v == "3": pf.suurim_palk(inimesed, palgad)
    elif v == "4": pf.vaikseim_palk(inimesed, palgad)
    elif v == "5": pf.jarjesta_palgad(inimesed, palgad)
    elif v == "6": pf.vordsed_palgad(inimesed, palgad)
    elif v == "7": pf.palga_otsing(inimesed, palgad)
