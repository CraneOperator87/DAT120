sum_mat = 0
sum_drikke = 0
sum_annet = 0

def skriv_inn_pris():
    pris = input("Pris: ")
    if pris == "":
        return None
    try:
        pris = float(pris)
        return pris
    except ValueError:
        print("Feilformatert pris")
        return None

def skriv_inn_vartype():
    while True:
        type_vare = input(
            "Mat (m), drikke (d) eller annet (a): "
        ).strip().lower()

        if type_vare and type_vare[0] in ("m", "d", "a"):
            return type_vare[0]

        print("Skriv m, d eller a.")
        
        

fortsetter = True
print("Skriv inn priser på varer og type vare. Avslutt med negativ pris")
while fortsetter:
    pris = skriv_inn_pris()
    if pris < 0.0:
        fortsetter = False
        break
    type_vare = skriv_inn_vartype()
    if type_vare == "m":   sum_mat += pris; print(f"{sum_mat:.2f}kr,- : lagt til kategori \"Mat\"")
    elif type_vare == "a": sum_annet += pris; print(f"{sum_annet:.2f}kr,- : lagt til kategori \"Annet\"")
    elif type_vare == "d": sum_drikke += pris ; print(f"{sum_drikke:.2f}kr,- : lagt til kategori \"Drikke\"")
print("Sum mat: ", sum_mat) 
print("Sum drikke: ", sum_drikke)
print("Sum annet: ", sum_annet)
