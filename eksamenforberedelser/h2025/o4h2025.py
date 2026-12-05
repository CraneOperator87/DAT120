# Nøstete løkker 

liste = [2, 9, 5, 6, 7, 8, 7, 6, 5, 3]
antall_elementer = 3

for gruppe in range(len(liste) - antall_elementer + 1):
    tallgruppe = []
    for offset in range(antall_elementer):
        tallgruppe.append(liste[gruppe + offset])
    
    print(gruppe)