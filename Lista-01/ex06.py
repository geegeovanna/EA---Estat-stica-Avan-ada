import pandas as pd
import matplotlib.pylab as plt

dados = {
    "Time": ["Palmeiras", "Flamengo", "Corinthians", "São Paulo", "Santos"],
    "Pontos": [48, 46, 41, 38, 35]
}

df = pd.DataFrame(dados)

print(df.head())

plt.title("Pontuação dos times")
plt.bar(df["Time"], df["Pontos"])

plt.show()