gyldigeValg = ["M", "MAT", "D", "DRIKKE", "K", "KAKER"]
Sum = {"Mat" : 0, "Drikke" : 0, "Kaker" : 0}

def vareType(valg):
    if valg in ("D", "DRIKKE"): return "Drikke"
    elif valg in ("M", "MAT"): return "Mat"
    elif valg in ("K", "KAKER"): return "Kaker"

    else: 
        print(
            "Ugyldig valg! Prøv igjen."
        )

def salg(kategori):
    pris = float(input(
            f"Du har valgt kategorien: {kategori}."
            "\nSkriv inn summen av dagen salg: "
        ))
    Sum[kategori] += pris
    print(
        f"Du har lagt til {pris}kr,- i kategorien: {kategori}"
        f"\nTotalen for kategorien {kategori} er nå: {Sum[kategori]}kr,-"
    )
    
tekst = "Velkommen til kiosk-salg-registeret."; print(tekst); print("_" * len(tekst))
print(
    "Skriv inn bokstaven \"Q\" for å avslutte programmet"
)

while True:
    try:
        print("_" * len(tekst))
        brukerInput = input(
            "\nSkriv inn kategori varen befinnes i:" \
            "\n(\"M/m\")/(\"Mat\")" \
            "\n(\"D/d\")/(\"Drikke\")" \
            "\n(\"K/k\")/(\"kaker\")" \
            "\nVaren befinnes i: "
            ).upper()
        
        if brukerInput in gyldigeValg:
            kategori = vareType(brukerInput)
            salg(kategori)
        elif brukerInput == "Q":
            print(
                f"Brukeren har valgt å avslutte programmet."
                f"Programmet avsluttes."
            )  
            break

        else: 
            print(
                "Ikke godkjent valg! Prøv på nytt.\n"
                )

    except ValueError:
        print(
            "Feil Input! Venligst prøv igjen."
            )


