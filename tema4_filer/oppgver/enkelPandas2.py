import pandas as pd

data = pd.read_csv(
    "tema4_filer/utdelt/bronntrykk.txt", #Filnavn
    sep=";"                              #Seperator ";"
    )

print(f"Skriver ut kunn første rad:\n{data.iloc[0]}\n")
print(f"Skriver ut kunn rad nummer 4:\n{data.iloc[3]}\n")
print(f"Skriver fra rad 2 til rad 4:\n{data.iloc[2:5]}\n")