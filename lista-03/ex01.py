import pandas as pd
import matplotlib as plt

notas = [7, 8, 6, 9, 7, 5, 8, 7, 10, 6, 8, 9, 7, 5, 6, 8, 7, 9, 8, 10]

# Criando uma serie
serie = pd.Series(notas)

# Frequencia absoluta
fab = serie.value_counts()

# Frequencia relativa
fr = serie.value_counts(normalize=True)

# Frequencia acumulada
fac = fab.cumsum()

tabela = pd.DataFrame({
    "F_absoluta": fab,
    "F_relativa": fr,
    "F_acumulada": fac
})

# Grafico de barras
fab.plot(kind="bar")
plt.title("Frequencia das notas")
plt.xlabel("Notas")
plt.ylabel("Frequencia")
plt.show()

# Grafico de pizza
fab.plot(
    kind="pie",
    autopct="%1.1%"
)

plt.title("Frequencia das notas")

