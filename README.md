# Pipeline de Dados IoT - Monitoramento de Temperatura

## Descrição do Projeto
Este projeto implementa um pipeline de dados para processar leituras de temperatura de dispositivos IoT e gerar um dashboard interativo usando Streamlit. Os dados são armazenados em um banco de dados PostgreSQL dentro de um contêiner Docker.

O objetivo é demonstrar a coleta, processamento e visualização de dados em tempo real, com insights sobre os dispositivos e horários de maior atividade.

---

## Tecnologias Utilizadas
- Python 3.x  
- PostgreSQL (Docker)  
- Pandas  
- SQLAlchemy  
- Streamlit  
- Plotly  

---

## Estrutura do Projeto
```
Trabalho da faculdade/
│
├─ venv/                     # Ambiente virtual Python
├─ inserir_dados.py          # Script para inserir dados CSV no PostgreSQL
├─ dashboard.py              # Dashboard Streamlit
├─ temperature_readings_iot.csv  # Arquivo CSV com os dados de temperatura
└─ README.md
```

---

## Como Configurar e Rodar

### 1. Clonar o Projeto
```bash
git clone URL_DO_REPOSITORIO
cd "Trabalho da faculdade"
```

### 2. Ativar o Ambiente Virtual
No Windows:
```powershell
.\venv\Scripts\activate
```

### 3. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 4. Iniciar o PostgreSQL com Docker
```powershell
docker run --name postgres-iot -e POSTGRES_USER=usuario -e POSTGRES_PASSWORD=sua_senha -e POSTGRES_DB=iotdb -p 5432:5432 -d postgres
```

### 5. Inserir os Dados no Banco
```powershell
python inserir_dados.py
```

### 6. Criar as Views SQL
Dentro do `psql` ou via script Python:
```sql
CREATE OR REPLACE VIEW avg_temp_por_dispositivo AS
SELECT device_id, AVG(temperature) AS avg_temp
FROM temperature_readings
GROUP BY device_id;

CREATE OR REPLACE VIEW leituras_por_hora AS
SELECT EXTRACT(HOUR FROM timestamp) AS hora, COUNT(*) AS contagem
FROM temperature_readings
GROUP BY hora
ORDER BY hora;

CREATE OR REPLACE VIEW temp_max_min_por_dia AS
SELECT DATE(timestamp) AS data, MAX(temperature) AS temp_max, MIN(temperature) AS temp_min
FROM temperature_readings
GROUP BY DATE(timestamp)
ORDER BY data;
```

### 7. Rodar o Dashboard
```powershell
streamlit run dashboard.py --server.headless true --browser.gatherUsageStats false
```
O navegador abrirá o dashboard mostrando os gráficos interativos com base nas views criadas.

---

## Explicação das Views

- **avg_temp_por_dispositivo**: calcula a média de temperatura registrada por cada dispositivo.  
- **leituras_por_hora**: mostra a quantidade de leituras por hora do dia, permitindo identificar horários com maior atividade.  
- **temp_max_min_por_dia**: apresenta as temperaturas máxima e mínima registradas em cada dia.

---

## Possíveis Insights
- Identificar dispositivos que registram temperaturas mais altas ou baixas.  
- Descobrir horários com maior frequência de leituras.  
- Comparar temperaturas máximas e mínimas ao longo dos dias para padrões ou anomalias.

---

## Capturas de Tela
- Média de Temperatura por Dispositivo: `imagens/avg_temp.png`
- Leituras por Hora do Dia: `imagens/leituras_hora.png`
- Temperaturas Máximas e Mínimas por Dia: `imagens/temp_max_min.png`

## Observações
- Certifique-se de que o CSV `temperature_readings_iot.csv` esteja na mesma pasta do projeto.  
- O script `inserir_dados.py` deve ser rodado **antes** do dashboard.  
- Mantenha o venv ativo durante toda a execução.


