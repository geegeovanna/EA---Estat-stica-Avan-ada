import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "Produto": ["Arroz", "Feijão", "Café", "Açúcar", "Leite", "Óleo", "Macarrão"],
    "Preço": [32, 11, 24, 6, 8, 9 ,7]
}

df = pd.DataFrame(dados)

plt.title("Gráfico de produtos")
plt.xlabel("Produto")
plt.ylabel("Preço")
plt.bar(df["Produto"], df["Preço"])
plt.show()