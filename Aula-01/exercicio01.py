import pandas as pd

dados = {
    "Nome": ["João", "Maria", "Pedro", "Ana"],
    "Idade": [18, 20, 19, 22]
}

df = pd.DataFrame(dados)

# Exibir o Dataframe
print(df)

# Visualizar as informações
print(df.head())

# Contar os registros
print(len(df))
print(df.shape)