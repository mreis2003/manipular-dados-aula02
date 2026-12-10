import pandas as pd

df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')
print(df_vendas.head(10))

#print(df_vendas.columns)

#Codigo do Produto', 'Produto', 'Unidades Vendidas',
#'Preco por Unidade (R$)', 'Faturamento Total (R$)', 'Satisfacao'],

print('\nUNIDADES FORAM VENDIDAS POR PERÍODO')
print(df_vendas['Unidades Vendidas'].sum())

print('\nMÉDIA DE PREÇOS')
print(df_vendas['Preco por Unidade (R$)'].mean())

print('\nMAIOR E MENOR FATURAMENTO TOTAL')
print(df_vendas[['Produto','Faturamento Total (R$)']].max())
print(df_vendas[['Produto', 'Faturamento Total (R$)']].min())

print('\nPRODUTOS COM BAIXAS AVALIAÇÕES')
print(df_vendas[df_vendas['Satisfacao']=='BAIXO'])
