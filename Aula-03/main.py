# import random

# alunos = ["Rogério", "Ricardo", "Shimada", "Caio", "Camila", "Vitor", "Geovanna", "Renan", "Carlos", "Miguel", "Flávia", "Sthevens", "Guilherme", "Raissa", "Matheus", "Felipe", "Endrew", "Gabriela", "Pedro"]

# # Reproduzir o mesmo experimento várias vezes
# random.seed(15)

# # sample - seleciona de forma aleatória uma quantidade determinada de elementos - não repete elementos
# amostra = random.sample(alunos, 3)

# print(amostra)

import pandas as pd

df = pd.read_csv("dados.csv")

nAmostra = 100

print(df.head())

amostra = df.sample(n=nAmostra, random_state=15)

# print(amostra.shape)

medPopulacao = df["idade"].mean()
medAmostra = amostra["idade"].mean()

print(f"Média população: {medPopulacao}")

print(f"Média da amostra: {medAmostra}")

print(f"Erro amostral: {medPopulacao - medAmostra}")