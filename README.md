# Códigos úteis em Python

Coleção de funções que uso no dia a dia com dados: leitura e carga rápida de bancos SQL para pandas, leitura de arquivos direto da web, exportação para Excel, paralelismo e alguns utilitários.

## Conteúdo

| Pasta | O que tem |
|---|---|
| `sql/` | Conexão com Oracle e SQL Server; leitura em blocos com tipagem automática (bem mais rápida que `pd.read_sql` em tabelas grandes); classe `Sqlx` para criar tabelas e inserir DataFrames com `fast_executemany` |
| `scrapping/` | Lê CSV/TXT direto de uma URL ou de dentro de um ZIP na web, retornando um DataFrame |
| `excel/` | Exporta vários DataFrames para um mesmo arquivo Excel, uma aba por DataFrame, inclusive com colunas MultiIndex |
| `paralelismo-assincronismo/` | Requisições HTTP assíncronas com `aiohttp` e execução de funções em várias threads ou processos coletando os retornos |
| `cython/` | Exemplo de função compilada com Cython, com medição do tempo de execução |
| `collections/` | Salvar e carregar objetos com pickle, listar métodos e atributos, ler TXT em DataFrame |
| `dates/` | Gera sequências de ano-mês (AAAAMM) |

## Exemplo

```python
from sql.conexao_sql_server import connect
from sql.sql_server_pandas import export_sql
from sql.query_sql_server_pandas import read_sql

cnn = connect("ODBC Driver 17 for SQL Server", "meu-servidor", db="minha_base")
df = read_sql("select * from vendas", cnn)
export_sql("vendas_copia", df, cnn, existe="replace")
```

## Dependências

Cada pasta usa só o que precisa: `pandas`, `numpy`, `requests`, `openpyxl`, `pyodbc`, `cx_Oracle`, `aiohttp`, `multiprocess` e `cython`.
