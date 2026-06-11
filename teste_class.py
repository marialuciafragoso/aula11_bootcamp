from csv_class import CsvProcessor
# import pandas as pd

arquivo_csv = './exemplo.csv'


arquivo_CSV = CsvProcessor(arquivo_csv)
arquivo_CSV.carregar_csv()  # Load the CSV
filtrado = arquivo_CSV.filtrar_por(['estado', "idade"], ['PE', 35])
print(filtrado)


# filtro = 'estado'
# limite = 'SP'