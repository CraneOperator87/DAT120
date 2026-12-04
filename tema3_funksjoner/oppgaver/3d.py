def perfektTall(tall):
    summen = 0
    for kandidat in range(1, tall):
        if tall % kandidat == 0:
            summen += kandidat
    return summen == tall

tall = int(input(
    "Skriv inn en heltall for å sjekke om tallet ditt er et perfekt tall: "
))

print(f"{perfektTall(tall)}")