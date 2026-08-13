import pandas as pd

dados = {
    "Produto": ["Mouse", "Teclado", "Monitor", "Webcam", "Headset"],
    "Categoria": ["Periférico", "Periférico", "Vídeo", "Vídeo", "Áudio"],
    "Preco": [80, 120, 900, 250, 300],
    "Quantidade": [10, 8, 4, 6, 5]
}

df= pd.DataFrame(dados)

print(df)
print(df.shape)
print(df.info())
print(df.describe())
print(df[["Produto", "Preco"]])
print(df.iloc[0: 2])
print(df.iloc[df["Preco"].idxmax()])
df["Valor_Estoque"] = df["Preco"] * df["Quantidade"]
print(df)
print(df.iloc[df["Valor_Estoque"].idxmin()])
print(df.iloc[df["Valor_Estoque"].idxmax()])
print(sum(df["Valor_Estoque"]))

