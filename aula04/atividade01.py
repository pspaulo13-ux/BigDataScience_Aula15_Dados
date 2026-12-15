import pandas as pd
from sqlalchemy import create_engine

host = 'localhost' #127.0.0.1
user = 'root'
password = ''
database = 'bd_aula14_out2026'          
engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')  



query1df = pd.read_sql('SELECT * FROM materiais_construcao', engine)
print(query1df)

query2 = 'Select produto, preco from materiais_construcao'
query2df = pd.read_sql(query2, engine)
print(query2df)

query3 = "Select * from materiais_construcao where categoria = 'cimento'"   
query3df = pd.read_sql(query3, engine)
print(query3df)

query4 = "Select * from materiais_construcao where preco > 200"
query4df = pd.read_sql(query4, engine)
print(query4df)

query5 = """Select * from materiais_construcao where quantidade_vendida > 3000 and categoria = 'cimento'"""
query5df = pd.read_sql(query5, engine)
print(query5df)

query6 = """Select * from materiais_construcao where fornecedor = 'local' or fornecedor = 'votoran'"""
query6df = pd.read_sql(query6, engine)  
print(query6df)