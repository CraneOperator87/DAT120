import csv
import matplotlib.pyplot as plt

fil = "eksamenforberedelser/innvandringstatestikk/utdelt/innvandring.csv"


årstall = []

with open(fil, "r", encoding="ISO-8859-1") as data:
    leser = csv.reader(data, delimiter=";")
    next(leser)
    overskrifter = next(leser)

    for overskrift in overskrifter[2:]:
        år = int(overskrift.split()[-1])
        årstall.append(år)

    for rad in leser:
        kontinent = rad[0]
        målinger = [int(verdi) for verdi in rad[2:]]
        plt.plot(årstall, målinger, label=kontinent)

plt.xlabel("År")
plt.ylabel("Antall innvandrere")
plt.title("Innvandring til Norge etter kontinent og år")
plt.legend()
plt.show()

