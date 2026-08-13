import pandas as pd

num = {
    "Numeros": [12, 25, 18, 40, 32, 11, 9, 28, 37, 15]
}

df = pd.DataFrame(num)

print(len(df))
print(sum(df["Numeros"]))
# média
print(df["Numeros"].mean())
print(df["Numeros"].max())
print(df["Numeros"].min())

df_ordenado = df.sort_values(by='Numeros', ascending=False)
print(df_ordenado)