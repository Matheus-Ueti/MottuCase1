# ============================================
# 📊 ANÁLISE DO CASE MOTTU 2025
# Foco: Mecânicos e o programa "Faixa Preta"
# Autor: Matheus Munuera Ueti Ferraz
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import os

# Configurar matplotlib para exibir gráficos
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# --- 1. Carregar os dados ---
print("📁 Diretório atual:", os.getcwd())
print("📄 Arquivos Excel encontrados:", [f for f in os.listdir() if '.xlsx' in f])
print("-" * 60)

# Use o caminho completo porque o Python está rodando de outra pasta
path = "/home/matheus/Desktop/Python/case/Dados_Apoio_2025 (1).xlsx"

# Verificar se o arquivo existe
if not os.path.exists(path):
    print(f"❌ ERRO: Arquivo '{path}' não encontrado!")
    print(f"📁 Diretório atual: {os.getcwd()}")
    exit()

sheet = "Q1_turnover_mechanic_split"

# Ler o arquivo
print(f"📖 Lendo arquivo: {path}")
print(f"📑 Aba: {sheet}")
df = pd.read_excel(path, sheet_name=sheet)

# Visualizar estrutura dos dados
print("\n✅ Arquivo carregado com sucesso!")
print("Colunas disponíveis:", df.columns.tolist())
print("\nPrimeiras linhas do dataset:")
print(df.head())
print("-" * 60)

# --- 2. Limpar e padronizar dados ---
df.columns = df.columns.str.lower().str.strip()

# --- 3. GRÁFICO 1: Turnover mensal por grupo ---
print("\n📊 Gerando Gráfico 1: Turnover Mensal...")
turnover_group = df.groupby(["mes", "grupo"])["turnover_mensal"].mean().reset_index()

plt.figure(figsize=(12, 6))
for grupo in turnover_group["grupo"].unique():
    data = turnover_group[turnover_group["grupo"] == grupo]
    plt.plot(data["mes"], data["turnover_mensal"], marker="o", linewidth=2, markersize=8, label=grupo)

plt.title("Turnover Mensal - Mecânicos Treinados vs Não Treinados", fontsize=14, fontweight='bold')
plt.xlabel("Mês", fontsize=12)
plt.ylabel("Taxa de Turnover (%)", fontsize=12)
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("grafico_1_turnover_mensal.png", dpi=300, bbox_inches='tight')
print("✅ Gráfico 1 salvo: grafico_1_turnover_mensal.png")
plt.show()

# --- 4. Análise de turnover médio por grupo ---
print("\n📊 Turnover médio por grupo:")
group_avg = df.groupby("grupo")["turnover_mensal"].mean()
print(group_avg)

# --- 5. GRÁFICO 2: Comparação de turnover médio ---
print("\n📊 Gerando Gráfico 2: Comparação de Turnover Médio...")
plt.figure(figsize=(10, 6))
colors = ['#2ecc71', '#e74c3c']
group_avg.plot(kind='bar', color=colors, edgecolor='black', linewidth=1.5)
plt.title("Turnover Médio - Mecânicos Treinados vs Não Treinados", fontsize=14, fontweight='bold')
plt.xlabel("Grupo", fontsize=12)
plt.ylabel("Turnover Médio (%)", fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig("grafico_2_turnover_medio.png", dpi=300, bbox_inches='tight')
print("✅ Gráfico 2 salvo: grafico_2_turnover_medio.png")
plt.show()

# --- 6. GRÁFICO 3: Saídas mensais ---
print("\n📊 Gerando Gráfico 3: Saídas Mensais...")
saidas_group = df.groupby(["mes", "grupo"])["saidas_mes"].sum().reset_index()

plt.figure(figsize=(12, 6))
for grupo in saidas_group["grupo"].unique():
    data = saidas_group[saidas_group["grupo"] == grupo]
    plt.plot(data["mes"], data["saidas_mes"], marker="s", linewidth=2, markersize=8, label=grupo)

plt.title("Saídas Mensais - Mecânicos Treinados vs Não Treinados", fontsize=14, fontweight='bold')
plt.xlabel("Mês", fontsize=12)
plt.ylabel("Número de Saídas", fontsize=12)
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("grafico_3_saidas_mensais.png", dpi=300, bbox_inches='tight')
print("✅ Gráfico 3 salvo: grafico_3_saidas_mensais.png")
plt.show()

# --- 7. GRÁFICO 4: Ativos vs Saídas ---
print("\n📊 Gerando Gráfico 4: Ativos vs Saídas...")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Gráfico de ativos
ativos_group = df.groupby(["mes", "grupo"])["ativo_mes"].sum().reset_index()
for grupo in ativos_group["grupo"].unique():
    data = ativos_group[ativos_group["grupo"] == grupo]
    ax1.plot(data["mes"], data["ativo_mes"], marker="o", linewidth=2, label=grupo)

ax1.set_title("Mecânicos Ativos por Mês", fontsize=12, fontweight='bold')
ax1.set_xlabel("Mês", fontsize=10)
ax1.set_ylabel("Número de Ativos", fontsize=10)
ax1.legend()
ax1.grid(True, alpha=0.3)
ax1.tick_params(axis='x', rotation=45)

for grupo in saidas_group["grupo"].unique():
    data = saidas_group[saidas_group["grupo"] == grupo]
    ax2.plot(data["mes"], data["saidas_mes"], marker="s", linewidth=2, label=grupo)

ax2.set_title("Saídas por Mês", fontsize=12, fontweight='bold')
ax2.set_xlabel("Mês", fontsize=10)
ax2.set_ylabel("Número de Saídas", fontsize=10)
ax2.legend()
ax2.grid(True, alpha=0.3)
ax2.tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig("grafico_4_ativos_vs_saidas.png", dpi=300, bbox_inches='tight')
print("✅ Gráfico 4 salvo: grafico_4_ativos_vs_saidas.png")
plt.show()

# --- 8. Estatísticas descritivas ---
print("\n" + "="*60)
print("📊 ESTATÍSTICAS DESCRITIVAS")
print("="*60)
print("\n📈 Resumo geral:")
print(df[["ativo_mes", "saidas_mes", "turnover_mensal"]].describe())

print("\n🎯 Resumo por grupo:")
summary = df.groupby("grupo")[["ativo_mes", "saidas_mes", "turnover_mensal"]].agg(['mean', 'median', 'std'])
print(summary)

# --- 9. GRÁFICO 5: Barra horizontal anotada (fácil para documentação) ---
print("\n📊 Gerando Gráfico 5: Turnover Médio (Barra Horizontal anotada)...")
turnover_sorted = group_avg.sort_values()
plt.figure(figsize=(8, 4))
ax = turnover_sorted.plot(kind='barh', color=['#3498db', '#9b59b6'], edgecolor='black')
plt.title("Turnover Médio - Fácil de Entender", fontsize=14, fontweight='bold')
plt.xlabel("Turnover Médio (%)", fontsize=12)
plt.grid(axis='x', alpha=0.3)

# Anotar valores ao lado das barras
max_val = turnover_sorted.max()
for i, v in enumerate(turnover_sorted.values):
    ax.text(v + max_val * 0.02, i, f"{v:.1f}%", va='center', fontsize=10)

plt.tight_layout()
plt.savefig("grafico_5_turnover_barra_horizontal.png", dpi=300, bbox_inches='tight')
print("✅ Gráfico 5 salvo: grafico_5_turnover_barra_horizontal.png")
plt.show()

# --- 10. GRÁFICO 6: Pizza com proporção de saídas por grupo ---
print("\n📊 Gerando Gráfico 6: Proporção de Saídas (Pizza)...")
total_saidas = df.groupby("grupo")["saidas_mes"].sum()
plt.figure(figsize=(6, 6))
colors = ['#f39c12', '#e67e22']
total_saidas.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=colors,
                  counterclock=False, ylabel='', textprops={'fontsize': 10})
plt.title("Proporção de Saídas por Grupo", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig("grafico_6_proporcao_saidas_pizza.png", dpi=300, bbox_inches='tight')
print("✅ Gráfico 6 salvo: grafico_6_proporcao_saidas_pizza.png")
plt.show()


print("\n✅ Análise concluída!")
print(f"📁 Gráficos salvos na pasta: {os.getcwd()}")
print("\nArquivos gerados:")
print("  1. grafico_1_turnover_mensal.png")
print("  2. grafico_2_turnover_medio.png")
print("  3. grafico_3_saidas_mensais.png")
print("  4. grafico_4_ativos_vs_saidas.png")
print("  5. grafico_5_turnover_barra_horizontal.png")
print("  6. grafico_6_proporcao_saidas_pizza.png")