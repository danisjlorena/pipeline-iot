import pandas as pd
from sqlalchemy import create_engine

# ================================
# 1. Configurar conexão com o Postgres
# ================================
# Substitua 'usuario' e 'senha' pelo que você colocou no Docker
engine = create_engine('postgresql://usuario:senha@localhost:5432/iotdb')

# ================================
# 2. Ler o CSV
# ================================
# Substitua pelo nome do seu CSV, se for outro
csv_file = 'temperature_readings_iot.csv'

# Ler o CSV
df = pd.read_csv(csv_file)

# ================================
# 3. Ajustar colunas para a tabela
# ================================
# Seleciona e renomeia as colunas que o banco espera
# Para CSV de teste com colunas: device_id, temperature, timestamp
# Se seu CSV tiver nomes diferentes, ajuste aqui
df = df.rename(columns={
    'device_id': 'device_id',
    'temperature': 'temperature',
    'timestamp': 'timestamp'
})

# Selecionar apenas as colunas necessárias
df = df[['device_id', 'temperature', 'timestamp']]

# ================================
# 4. Inserir os dados na tabela
# ================================
df.to_sql('temperature_readings', engine, if_exists='append', index=False)

print("Dados inseridos com sucesso!")
