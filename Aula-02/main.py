# import pandas as pd

# dados = {
#     "Nome": ["Ana", "Carlos", "João", "Felipe", "Marcos", "José"],
#     "Idade": [20, 25, 63, 10, 58, 25],
#     "Nota": [10, 5, 9, 8, 7, 3]
# }

# df = pd.DataFrame(dados)

# print(df.shape)
# print(df.columns)
# print(df.Nome)
# print(type(df["Idade"]))
# print(df["Nome"], df["Nota"])
# print(df.iloc[4, 2])
# print(df["Nota"].max())
# print(df["Nota"].min())
# print(df["Nota"].mean())
# print(df["Nota"].sum())
# df["Nota_final"] = df["Nota"] + 1.3
# print(df)

# import pandas as pd

# dados = {
#     "Produto": ["Mouse", "Teclado", "Monitor", "Gabinete"],
#     "Preço": [80, 50, 800, 250],
#     "Quantidade": [10, 50, 15, 25]
# }

# df = pd.DataFrame(dados)

# df["Valor_total"] = df["Preço"] * df["Quantidade"]

# print(df[(df["Quantidade"] < 20) & (df["Preço"] < 300)])

# V e V = V
# V e F = F
# F e V = F
# F e F = F

import pandas as pd
df = pd.read_csv("dados.csv")

# print(df)
# print(df.head())
# print(df.shape)
# print(df.info())
print(df.describe())