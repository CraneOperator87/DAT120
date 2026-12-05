"""

Hopp over tittellinja og les overskriftene.
Hent årstallene fra overskriftene etter de to første kolonnene.
For hver datarad, bruk energikilden som navn og verdiene som y-verdier.
Plott alle fire kategoriene med navn i forklaringen.

"""

fil = "eksamenforberedelser/energioving/fornybar_energi.csv"

import csv
import matplotlib.pyplot as plt

årstall = []

with open(fil, "r", encoding= "utf-8") as data: # with open('filnavn', 'funksjon', 'encoding=')
    leser = csv.reader(data, delimiter=";") 
    next(leser)
    overskrifter = next(leser) # Overskriften med årstallene

    for overskrift in overskrifter[2:]:  # Siden titlene til verdiene er i overskrift (se csv)
        år = int(overskrift.split()[-1]) # Så leser vi fra datakolonne 2, og bruker siste verdi
        årstall.append(år) # 'Kilde:' (0) 'Enhet:'(1) § Fra og med-> 'Produksjon 2016' (2) ->
                           # 'produksjon' '2016' [-1] == '2016'
    for rad in leser: # Siden vi hoppet over de første to radene, er vi på linje 3 (2)
        kilde = rad[0]
        målinger = [int(verdi) for verdi in rad[2:]]
        plt.plot(årstall, målinger, label=kilde)

plt.xlabel("Årstall")
plt.title("Kraftproduksjon")
plt.grid(True)
plt.legend()
plt.show()

    