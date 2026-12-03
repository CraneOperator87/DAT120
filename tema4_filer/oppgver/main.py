import pandas as pd

data = pd.read_csv(
    "tema4_filer/utdelt/bronntrykk.txt",
    sep= ";",    # Seperatoren vår
    header = None,  # Ingen linje skal brukes som kollonnenavn, vi skal kun ha dataverdi
    names = ["linje"] # Vår egendefinert kollonenavn
)

print(f"Før:\n{data}\n\n__________\n")

for indeks, rad in data.iterrows():
    linjenummer = indeks + 1
    linje = rad["linje"].strip() # Fjerner alle mellomrom i starten og slutten av linjen

    if linje == "": continue # Ingorer tomme rader
    if linje.startswith("#"): continue # Ignorer kommentarrader

    linje = linje.replace(",", ".") # , -> .
    deler = linje.split() # Deller opp tall og enhet

    if len(deler) != 2:
        print(f"Feil format: Linjenummer {linjenummer}: '{linje}'")
        continue
        

    talltekst = deler[0]; enhet = deler[1]
    try:
        verdi = float(talltekst)
    except ValueError:
        print(f"Feil format. Ikke gyldig tall: Linjenummer {linjenummer}: '{linje}'")
        continue

    print(deler)

