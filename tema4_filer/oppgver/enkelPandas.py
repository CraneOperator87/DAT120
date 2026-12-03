import pandas as pd 

data = pd.read_csv(
    "tema4_filer/utdelt/bronntrykk.txt",    # Filnavnet
    sep=";"                                 # Seperatoren: "Data er seperert av en semi-kolon"
    )

"""
        #Den vanlige måten å lese fil
with open("tema4_filer/utdelt/bronntrykk.txt", "r") as fil:
    innhold = fil.read()
        
        #Den vanlige måten å skrive inn i fil
    with open("tema4_filer/utdelt/kopi_av_bronnetrykk.txt", "w") as fil:
        fil.write("Navn,Alder")
"""
print(data)

data.to_csv(
    "kopi_av_bronnetrykk.txt", # Nye navnet til filen som skal skrives
    index=True, # Index: Om pandas skal skrive en kollone med tall for hver rad.
    sep=";"     # Seperator
    )

print(f"Skriver ut de fem første kollonene:\n{data.head()}\n")
print(f"Viser antall rader og kolloner (Rader / Kolloner):\n{data.shape}\n")
print(f"Viser kolonnenavn:\n{data.columns}\n")
print(f"Viser datatypene:\n{data.info()}\n")

#print(data["Trykk"])        # Printer ut kollonen "Trykk"
#print(data["Trykk"].mean()) # Får gjennomsnittet av verdiene i kolonnen