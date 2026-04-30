import pandas as pd
import numpy as np

# 1. Simulando a base de dados de produção
data = {
    'lote_id': [f'BATCH-{i:03d}' for i in range(1, 11)],
    'produto': ['Xarope Pharma' if i % 2 == 0 else 'Comprimido Bio' for i in range(1, 11)],
    'temperatura_c': [22.5, 23.1, 26.8, 22.9, 21.2, 28.5, 23.0, 22.1, 19.5, 22.8],
    'ph_obtido': [7.1, 6.9, 7.5, 7.0, 6.8, 8.2, 7.1, 6.9, 5.5, 7.0],
    'operador': ['Gabriel F.' for _ in range(10)]
}

df = pd.DataFrame(data)

# 2. Definindo os Limites de Qualidade (Regras de Negócio)
TEMP_MAX = 25.0
PH_MIN = 6.5
PH_MAX = 7.5

# 3. Lógica de Analista: Identificando Desvios Automáticos
def verificar_conformidade(row):
    desvios = []
    if row['temperatura_c'] > TEMP_MAX:
        desvios.append(f"Temperatura Alta ({row['temperatura_c']}°C)")
    if row['ph_obtido'] < PH_MIN or row['ph_obtido'] > PH_MAX:
        desvios.append(f"pH fora do range ({row['ph_obtido']})")
    
    return ", ".join(desvios) if desvios else "CONFORME"

# Aplicando a função no DataFrame
df['status_qualidade'] = df.apply(verificar_conformidade, axis=1)

# 4. Filtrando apenas os lotes que precisam de revisão (Quarentena)
quarentena = df[df['status_qualidade'] != "CONFORME"]

# 5. Exportando os resultados
print("--- RELATÓRIO DE CONFORMIDADE AUTOMÁTICO ---")
print(df[['lote_id', 'status_qualidade']])

# Exporta para CSV (Pronto para o RH ou Garantia da Qualidade ler)
df.to_csv('relatorio_conformidade_lotes.csv', index=False)
print(f"\n[SUCESSO] Relatório gerado com {len(quarentena)} desvios encontrados.")
