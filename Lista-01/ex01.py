import pandas as pd

dados = {
    "Nome": ["João", "Maria", "Pedro", "Ana", "Lucas", "Julia", "Carlos", "Fernanda"],
    "Idade": [18, 20, 19, 22, 21, 18, 23, 20]
}

df = pd.DataFrame(dados)

# 1 - exibe o dataframe
print(df)
# 2 - mostra os 5 primeiros registros
print(df.head(5))
# 3 - mostra as informações do dataframe
df.info()
# 4 - mostra o resumo estatistico
df.describe()