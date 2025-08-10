import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

df_limpo.head()

df_limpo('seniordade').value.counts().plot(kind='bar', title="Distribuição de senioridade")

#sns e plt testes

sns.barplot(data=df_limpo, x='senioridade', y="usd")
plt.title("Salário médio por senioridade")
plt.xlabel("Senioridade")
plt.ylabel("Salário médio anual em USD")

df_limpo.groupby('senioridade')['usd'].mean().sort_values(ascending=False)

ordem = df_limpo.groupby('senioridade')['usd'].mean().sort_values(ascending=False).index

plt.figure(figsize=(0,4))
sns.histplot(df_limpo['usd'], beans = 50, kde=True)
plt.title("Salário médio por senioridade")
plt.xlabel("Senioridade")
plt.ylabel("Salário médio anual em USD")

plt.figure(figsize=(0,4))
sns.boxplot(x=df_limpo['usd'])
plt.title("Salário médio por senioridade")
plt.xlabel("Senioridade")
plt.ylabel("Salário médio anual em USD")

ordem_senioridade = ['junior, ''pleno', 'senior', 'executivo']
sns.boxplot(df_limpo['usd'], beans = 50, kde=True)
plt.title("Salário médio por senioridade")
plt.xlabel("Senioridade")
plt.ylabel("Salário médio anual em USD")