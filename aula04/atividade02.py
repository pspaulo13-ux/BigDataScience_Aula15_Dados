import pandas as pd
import numpy as np

df = pd.read_csv('./aula04/planilha_moveis.csv')
print(df)

df['Faturamento'] = df['Vendidos'] * df['Preco']
print(df)

array_faturamento = np.array(df['Faturamento'])
print(array_faturamento)

media = np.mean(array_faturamento)
mediana = np.median(array_faturamento)

print(f'Média:\n{media:.2f}')
print(f'Mediana:\n{mediana:.2f}')

q1 = np.quantile(array_faturamento, 0.25)
q2 = np.quantile(array_faturamento, 0.50)
q3 = np.quantile(array_faturamento, 0.75)

print(f'Q1:{q1:.2f}')
print(f'Q2:{q2:.2f}')
print(f'Q3:{q3:.2f}')

print(f'\n\nProdutos com menores vendas')
print(df[df['Faturamento'] < q1]) 














