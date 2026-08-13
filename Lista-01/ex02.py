import pandas as pd

dados = {
    "Produto": ["Mouse", "Teclado", "Monitor", "Webcam", "Headset"],
    "Preço": [85, 150, 980, 220, 320],
    "Quantidade": [12, 8, 4, 10, 6]
}

df = pd.DataFrame(dados)

# 1 - mostra quantos produtos existem
print(len(df))
# 2 - mostra qual produto possui maior preço
print(max(df["Preço"]))
# 3 - mostra qual produto possui menor preço
print(min(df["Preço"]))
# 4 - mostra a quantidade total
print(sum(df["Quantidade"]))

# print(df.min())
# print(df.min())