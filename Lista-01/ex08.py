import pandas as pd
import matplotlib.pyplot as plt

livros = {
    "Nome": ["Trono de Vidro", "A corte de chamas prateadas", "Fogo e sangue", "A Rainha Vermelha", "A hipótese do amor", "O despertar da lua caida", "Ignis lacrimosa", "O principe cruel", "O massacre da familia hope", "Quarta asa"],
    "Genero": ["Fantasia Épica", "Romantasia", "Fantasia Épica", "Distopia", "Romance", "Romantasia", "Romantasia", "Fantasia YA", "Mistério", "Romantasia"],
    "Autor": ["Sarah J. Maas", "Sarah J. Maas", "George R.R. Martin", "Victoria Aveyard", "Ali Hazelwood", "Sarah A. Parker", "Thaisa Telles", "Holly Black", "Riley Sager", "Rebecca Yarros"]
}

df = pd.DataFrame(livros)

print(df)

plt.bar(df["Nome"], df["Genero"])
plt.show()
plt.bar(df["Nome"], df["Autor"])
plt.show()
plt.bar(df["Autor"], df["Genero"])
plt.show()

print(df.head())
print(df.describe())
df.info()