class Kiosk:
    def __init__ (self, navn, salgsvarer, fortjeneste):
        self.kiosknavn = navn
        self.salgsvarer = salgsvarer
        self.fortjeneste = fortjeneste

    def leggTil(self, vare):
        self.salgsvarer.append(vare)

    def fjern(self, vare):
        self.salgsvarer.remove(vare)

    def endre(self, vare, valg):
        if valg == 1:
            vare.navn = input(
                f"Skriv navnet du vil endre \"{vare.navn}\" til: "
            )

        elif valg == 2:
            vare.varetype = input(
                f"Skriv inn endringen på varetypen til \"{vare.navn}\": "
            )

        elif valg == 3:
            vare.antall = int(input(
                f"Skriv det nye antallet for \"{vare.navn}\": "
            ))

        elif valg == 4:
            vare.innkjopsPris = float(input(
                f"Skriv inn den nye innkjøpsprisen for \"{vare.navn}\": "
            ))

        elif valg == 5:
            vare.salgsPris = float(input(
                f"Skriv inn den nye salgsprisen for \"{vare.navn}\""
            ))
        else:
            print("Ugyldig feltvalg.")
            return

        print(f"Varen er oppdatert:\n{vare}")

class Vare:
    def __init__ (self, navn, varetype, antall, innkjopsPris, salgsPris):
        self.navn = navn
        self.varetype = varetype
        self.innkjopsPris = innkjopsPris
        self.salgsPris = salgsPris
        self.antall = antall

    def __str__(self):
        return (
            f"{self.navn} ({self.varetype}), antall: {self.antall}, "
            f"Innkjøpspris: {self.innkjopsPris:.2f}, "
            f"Salgspris: {self.salgsPris:.2f}"
        )

eple = Vare("Eple", "Frukt", 10, 15, 20)
bananer = Vare("Bananer", "Frukt", 10, 15, 20)
cola = Vare("Cola", "Drikke", 10, 15, 20)
fanta = Vare("Fanta", "Drikke", 10, 15, 20)
kjekkspakke = Vare("Kjekkspakke", "Godteri", 10, 15, 20)

kiosk = Kiosk("SentrumKiosk", [eple, bananer, cola, fanta, kjekkspakke], 0)

def brukerValg():
    return input(
        f"Vennligst skriv inn en heltall (1-4, eller x) på valg av meny for {kiosk.kiosknavn}: "
        ).lower()

def brukermeny():
    tekst = f"Velkommen til kiosken {kiosk.kiosknavn}.\nVelg fra menyen (1-4), av mulige valg og tjenester."; print(tekst)
    print("_"*len(tekst), end="")
    fortsett = True
    while fortsett:
        try:
            print(
                    f"\n\n\nDu får nå 5 menyvalg."
                    f"\n(1) - Legg til en ny vare i {kiosk.kiosknavn}"
                    f"\n(2) - Fjern vare fra {kiosk.kiosknavn}"
                    f"\n(3) - Endre en eksisterende vare i {kiosk.kiosknavn}"
                    f"\n(4) - Vis varer innlagt i et bestemt kiosk."
                    f"\n(X) - Avslutt programmet\n"
                    )
            valg = brukerValg()
            if valg == "1": # Brukervalg Legg til vare
                fortsettvalg = True
                while fortsettvalg:
                    try:
                        navn = input(
                            f"\nVennligst oppgi navnet på varen: "
                        ); print(f"Varen med navn: '{navn}', opprettet.")
            
                        varetype = input(
                            f"\nVennligst oppgi varetypen til '{navn}'"
                        ); print(f"Varetypen '{varetype}' settes for {navn}")

                        antallgodkjent=True
                        while antallgodkjent:
                            try:
                                antall = int(input(
                                    f"\nVennligst oppgi en heltall for antall '{navn}': "
                                ))
                                if antall <= 0:
                                    print(
                                        "Ugyldig mengde med vare! Prøv igjen."
                                    )
                                else: 
                                    print(
                                         f"{antall} - {navn} settes inn i {kiosk.kiosknavn}"
                                    ); antallgodkjent = False

                            except ValueError:
                                print(
                                    "Kunn heltall er lov!"
                                )

                        innkjopPris = float(input(
                            f"\nVennligst oppgi inkkjøpsprisen for varen '{navn}' (Totalsum): "
                        )); print(f"Innkjøpspris: {innkjopPris:.2f}kr,- ({(innkjopPris/antall):.2f}kr,- per enhet)")
            
                        salgspris = float(input(
                             f"\nVennligst legg igjen en salgspris for '{navn}' (per enhet): "
                        )); print(f"Salgspris satt: {salgspris:.2f}")
            
                        nyVare = Vare(navn, varetype, antall, innkjopPris, salgspris)
                        kiosk.leggTil(nyVare)
                        print(f"\n\n\nVare: '{navn}', har blitt godkjent og opprettet som salgsvare i {kiosk.kiosknavn}!")
                        print(f"\nVareinformasjon:\n{nyVare}")

                        fortsettvalg = False
                                    
                    except ValueError:
                        print(
                            f"Syntax Error. Prv på nytt!"
                            )
                        
            elif valg == "2": # Brukervalg Fjern vare
                fortsettvalg = True
                while fortsettvalg:
                    try:
                        if not kiosk.salgsvarer:
                            print(
                                f"\n\nDet finnes ingen varer inne i {kiosk.kiosknavn}!\n\n"
                            ) 
                            fortsettvalg = False
                        else:
                            for nummer, vare in enumerate(kiosk.salgsvarer, start = 1):
                                print(  
                                        f"Vare: {vare} - {nummer}"    
                                )
                            valgtvare = int(input(
                                "\nFra listen oppgitt, velg heltalett som representerer varen: "
                            ))
                            if 1 <= valgtvare <= len(kiosk.salgsvarer):
                                vare_som_fjernes = kiosk.salgsvarer[valgtvare - 1]
                                kiosk.fjern(vare_som_fjernes)
                                print(f"Valg om å fjerne godkjet. Fjernet: {vare_som_fjernes}\n")
                                fortsettvalg = False
                            else:
                                print(
                                    "Ugyldig varenummer."
                                    )

                    except ValueError:
                        print(
                            f"Syntax Error. Prøv på nytt!"
                        )

            elif valg == "3": # Brukervalg Endre vare
                fortsettvalg = True
                while fortsettvalg:
                    try:
                        if not kiosk.salgsvarer:
                            print(
                                f"\n\nDet finnes ingen varer inne i {kiosk.kiosknavn}!\n\n"
                            ) 
                            fortsettvalg = False
                        else:
                            for nummer, vare in enumerate(kiosk.salgsvarer, start = 1):
                                print(  
                                        f"Vare: {vare} - {nummer}"    
                                )
                            valgtvare = int(input(
                                "\nFra listen oppgitt, velg heltalett som representerer varen: "
                            ))
                            if 1 <= valgtvare <= len(kiosk.salgsvarer):
                                vare_som_endres = kiosk.salgsvarer[valgtvare - 1]
                                print(
                                    "\nHva vil du endre?"
                                    "\n(1) Navn"
                                    "\n(2) Varetype"
                                    "\n(3) Antall"
                                    "\n(4) Innkjøpspris"
                                    "\n(5) Salgspris"
                                )
                                endringsvalg = int(input("Velg felt (1-5): "))
                                if 1 <= endringsvalg <= 5:
                                    kiosk.endre(vare_som_endres, endringsvalg)
                                    fortsettvalg = False
                                else:
                                    print("Ugyldig feltvalg.")
                            else:
                                print("Ugyldig varenummer.")

                    except ValueError:
                        print(
                            f"Syntax Error. Prøv på nytt!"
                        )

            elif valg == "4": # Valgmeny Vis Vare
                fortsettvalg = True
                while fortsettvalg:
                    try:
                        if not kiosk.salgsvarer:
                            print(
                                f"\n\nDet finnes ingen varer inne i {kiosk.kiosknavn}!\n\n"
                            ) 
                            fortsettvalg = False
                        else:
                            print(
                                f"\nVarer innlagt inn i {kiosk.kiosknavn}"
                                f"Totalt forskjellige varer: {len(kiosk.salgsvarer)}"
                            )
                            for nummer, vare in enumerate(kiosk.salgsvarer, start = 1): # Enumerate: Teller antall objekter, gir tall
                                print(  
                                        f"Vare: {vare} : {nummer}"    
                                )
                            fortsettvalg = False
                            
                    except ValueError:
                        print(
                            f"Syntax Error. Prøv på nytt!"
                        )

            elif valg == "x":
                fortsett = False
                print(
                    f"\n\n\n\n\nBrukerinput = x\nProgrammet avsluttes.\n\n"
                )
                                         
        except ValueError:
            print(
                f"Syntax Error. Prøv på nytt!"
            )

brukermeny()