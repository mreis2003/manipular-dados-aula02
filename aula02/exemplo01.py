# python -m venv venv
# source ./venv/Scripts/activate
# pip install pandas
# pip install openpyxl

import pandas as pd

#Recebendo os dados
df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')
print(df_vendas.head(10))
 
#Exibindo 2 colunas ao mesmo tempo (mais de uma série)
print('\nMaior Faturamento: ')
print(df_vendas[['Produto','Faturamento Total (R$)']])
 
print('\nTotal Faturamento: ')
print(f'Total: R$ {df_vendas['Faturamento Total (R$)'].sum()}')
 
print('\nMenor valor de Faturamento: ')
print(df_vendas['Faturamento Total (R$)'].min())
 
print('\nMaior Faturamento: ')
print(df_vendas[['Produto','Faturamento Total (R$)']].max())
 
print('\nMédia Faturamento: ')
print(f'Total:R${round(df_vendas['Faturamento Total (R$)'].mean(),2)}')
 
print('\nProdutos nível de Satisfação Alto')
print(f'Produto com números de satisfação alto: {df_vendas[df_vendas['Satisfacao']=='ALTO']}')
