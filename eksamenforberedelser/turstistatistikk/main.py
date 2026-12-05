import csv
import matplotlib.pyplot as plt

fil = "eksamenforberedelser/turstistatistikk/utdelt/turstier.csv"

fortsett = True

årstall = []

while fortsett:
    try: 
        with open(fil, "r", encoding="utf-8") as data:
            if data.readable():
                print(
                    "Filen er lesbar"
                    )
                fortsett = True
            else:
                print(
                    "Filen er ikke lesbar. Sjekk filnavn og sti."
                    )
                fortsett = False

            leser = csv.reader(data, delimiter=";")

            next(leser)  # Skip header rad
            overskrifter = next(leser)  # Hent overskrift


            for overskrift in overskrifter[2:]:
                år = int(overskrift.split()[-1])
                årstall.append(år)  

            for linjenummer, rad in enumerate(leser, start=3):
                tursti = rad[0]
                tursti_år = []
                mengde = []

                for indeks, år in enumerate(årstall):
                    feltindeks = indeks + 2

                    if feltindeks >= len(rad):
                        print(f"Linje {linjenummer}, {år}: mangler verdi. Hopper over verdien.")
                        continue

                    try:
                        verdi = int(rad[feltindeks])
                    except ValueError:
                        print(f"Linje {linjenummer}, {år}: ugyldig verdi {rad[feltindeks]!r}. Hopper over verdien.")
                        continue

                    tursti_år.append(år)
                    mengde.append(verdi)

                plt.plot(tursti_år, mengde, label=tursti)

            fortsett = False

    except FileNotFoundError:
        print(
            "Filen ble ikke funnet. Sjekk filnavn og sti."
            )
        fortsett = False

plt.xlabel("Årstall")
plt.ylabel("Antall besøkende")
plt.title("Antall besøkende på turstier over tid")
plt.legend()
plt.grid()
plt.xticks(årstall)
plt.tight_layout()
plt.show()