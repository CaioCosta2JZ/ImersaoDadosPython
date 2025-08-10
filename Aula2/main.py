import pandas as pd
import numpy as np


df = pd.read_csv("https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv")

df.isnull().sum()


df[df.isnull().any(axis=1)]

df_salarios = pd.DataFrame({
    'nome': ["Ana", "Bruno", "Carlos", "Daniele", "Val"],
    'salario': [4000, np.nan, 5000, np.nan, 100000],

})

df_salarios['salario_media'] = df_salarios['salario'].fillna(df_salarios['salario'].mean().round(2))

df_salarios['salario_mediana'] = df_salarios['salario'].fillna(df_salarios['salario'].median())

print(df_salarios)

#Temperatura

df_temperaturas = pd.DataFrame({
    "Dia" : ["Segunda", "Terça", "Quarta", "Quinta", "Sexta"],
    "Temperatura": [30, np.nan,np.nan,28,27]

})

df_temperaturas['preenchido_bfill'] = df_temperaturas['Temperatura'].bfill()

print(df_temperaturas)

#Cidades

df_cidades = pd.DataFrame({
    'nome': ["Ana", "Bruno", "Carlos", "Daniele", "Val"],
    'cidade': ["São Paulo", np.nan, "Curitiba", np.nan, "Belém"]

})

df_cidades['cidade_preenchida'] = df_cidades["cidade"].fillna("Não informado")
print(df_cidades)

df_limpo = df.dropna()
df_limpo.isnull().sum()
print(df_limpo)

df_limpo = df_limpo.assign(ano = df_limpo['ano'].astype("Int64"))