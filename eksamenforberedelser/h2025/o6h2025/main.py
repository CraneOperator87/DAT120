from datetime import datetime
import matplotlib.pyplot as plt

filnavn = "eksamenforberedelser/h2025/o6h2025/strommalinger.txt"

tidspunkter = []
verdier = []

with open(filnavn, "r", encoding="utf-8") as data:
    next(data)
    
    for linje in data:
        felter = linje.strip().replace(" ", "").split(";")
       
        dato = felter[1].strip()
        klokkeslett = felter[2].strip()
        verdi = float(felter[3].strip())

        tidspunkt = datetime.strptime(
            dato + " " + klokkeslett,
            "%Y-%m-%d %H.%M.%S"
        )

        tidspunkter.append(tidspunkt)
        verdier.append(verdi)


print(f"Maximalverdi: {max(verdier)}")
print(f"Minimumverdi:{min(verdier)}")
gjenomsnitt = sum(verdier) / len(verdier); print(f"Gjennomsnitt:{gjenomsnitt}")

plt.plot (tidspunkter, verdier)
plt.title("Strøm målinger")
plt.xlabel("Tidspunkt")
plt.ylabel("Strømverdi")
plt.grid(True)
plt.xticks(rotation=45)
plt.show()