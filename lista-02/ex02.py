import pandas as pd

dados = {
    "Nome": ["Ana", "Carlos", "João", "Felipe", "Marcos", "José", "Gabriel", "Barbara", "Joana", "Pedro"],
    "Idade": [20, 25, 63, 10, 58, 25, 16, 45, 65, 19],
    "Nota": [10, 5, 9, 8, 7, 3, 10, 7, 4, 8]
}

df = pd.DataFrame(dados)

print(df["Nota"].mean())
print(df.iloc[df["Nota"].idxmax()])
print(df.iloc[df["Nota"].idxmin()])
print(df.sort_values("Nota"))