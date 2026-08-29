import pandas as pd

tabela = pd.read_csv('dados.csv')

serie = tabela['estado']

print(serie.value_counts(normalize=True).sort_index() * 100)

frequencia = serie.value_counts().sort_index()
frequencia_acumulada = frequencia.cumsum()

tabela = pd.DataFrame({
    "Frequencia": frequencia,
    "Frequencia_relativa": frequencia / len(serie),
    "Frequencia_acumulada": frequencia_acumulada
})

print(tabela)