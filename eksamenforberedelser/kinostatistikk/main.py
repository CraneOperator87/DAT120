fil = "eksamenforberedelser/kinostatistikk/kinobesok.csv"

import csv
import matplotlib.pyplot as plt

fortsett = True 

årstall = []

while fortsett: 
    try:
        with open(fil, "r", encoding="utf-8") as data:
            if data.readable:
                print(
                    "Filopplastning velykket\nFilen er leselig\n\n\n"
                ); leser = csv.reader(data, delimiter=";")

            next(leser); overskrifter = next(leser)
            for overskrift in overskrifter[2:]:
                år = int(overskrift.split()[-1])   
                årstall.append(år)                          
            for rad in leser:
                sjanger = rad[0];
                besøkende = []
                for indeks, år in enumerate(årstall):
                    try:
                        verdi = int(rad[indeks + 2])
                    except ValueError:
                        verdi = None

                    besøkende.append(verdi)

                plt.plot(årstall, besøkende, marker ="o", label= sjanger)

            fortsett = False

    except FileNotFoundError:
            print(
                 "FileNotFoundError: Filen ble ikke funnet. Prøv på nytt!"
            ); fortsett = False

plt.grid()
plt.xlabel("Årstall")
plt.ylabel("Antall besøkende")
plt.xticks(årstall)
plt.legend()
plt.show()