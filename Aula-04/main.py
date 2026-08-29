import pandas as pd

notas = [
 7, 8, 6, 9, 7,
 5, 8, 7, 10, 6,
 8, 9, 7, 5, 6,
 8, 7, 9, 8, 10
]

serie = pd.Series(notas)

# frequencia absoluta - quantas vezes cada valor aparece - ordena pela frequencia
# print(serie.value_counts())

# sort_index - ordena pelo valor
# print(serie.value_counts().sort_index())

# frequencia relativa - normalize=True
# print(serie.value_counts(normalize=True))

# frequencia relativa - normalize=True em porcentagem
# print(serie.value_counts(normalize=True) * 100)

frequencia = serie.value_counts().sort_index()

# somatoria de frequencias
frequencia_acumulada = frequencia.cumsum()

tabela = pd.DataFrame({
    "Frequencia": frequencia,
    "Frequencia_relativa": frequencia / len(serie),
    "Frequencia_acumulada": frequencia_acumulada
})

print(tabela)