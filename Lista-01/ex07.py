import pandas as pd
import matplotlib.pyplot as plt

alunos = {
    "Nome": ["Ana", "João", "Jaqueline", "Joana", "Barbara", "Bruna", "Bruno", "Carla", "Cecilia", "Daniel", "Fabio", "Leandro", "Leonardo", "Leandra", "Maria", "Monica", "Joaquim", "Felipe", "Vanessa", "Fernanda"],
    "Idade": [15, 15, 16, 14, 16, 15, 15, 14, 14, 16, 16, 15, 15, 16, 16, 16, 14, 14, 15, 14],
    "Nota": [9, 8, 7, 3, 6, 7, 10, 10, 10, 4, 5, 2, 6, 6, 9, 8, 5, 6, 8, 7]
}

df = pd.DataFrame(alunos)

print(df)
print(df.head())
print(df.describe())
df.info()