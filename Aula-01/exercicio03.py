import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "Produto": ["Lápis", "Borracha", "Caderno", "Apontador"],
    "Preço": [2.5, 4.5, 29.9, 5],
    "Quantidade": [4, 2, 3, 1]
}

df = pd.DataFrame(dados)

plt.title("Preço dos produtos")
plt.xlabel("Produto")
plt.ylabel("Preço")
# plt.plot(
#     df["Produto"], df["Preço"],
#     color="#ff0000"
#     )
# plt.show()
plt.plot(
    df["Produto"], df["Quantidade"],
    color="#00ff00"
    )
plt.show()
# plt.bar(
# df["Quantidade"], df["Preço"]
#  width=0.5,
#  color="00ff00"
#)
# plt.show()