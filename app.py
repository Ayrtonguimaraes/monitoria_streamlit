import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# 1. Configuração inicial
# -------------------------------
st.set_page_config(
    page_title="Dashboard Operacional - LogiX Express",
    page_icon="🚚",
    layout="wide"
)

st.title("🚦 Dashboard Operacional — LogiX Express")
st.markdown("""
Painel de monitoramento de performance logística — **visão executiva**.  
Acompanhe **eficiência operacional**, **nível de serviço**, **satisfação do cliente** e **custos logísticos**.
""")

st.divider()

# -------------------------------
# 2. Simulação de dados (mock)
# -------------------------------
np.random.seed(42)
meses = pd.date_range("2024-01-01", periods=12, freq="M").strftime("%b")

otif = pd.DataFrame({
    "Mês": meses,
    "OTIF (%)": np.random.uniform(85, 98, 12).round(2)
})

motivos = pd.DataFrame({
    "Motivo": ["Atraso transportadora", "Falta de estoque", "Erro de endereço", "Clima", "Outros"],
    "Ocorrências": np.random.randint(50, 300, 5)
}).sort_values(by="Ocorrências", ascending=False)

tickets_semana = pd.DataFrame({
    "Dia": pd.date_range("2024-11-01", periods=7).strftime("%a"),
    "Tickets": np.random.randint(20, 80, 7)
})

csat = pd.DataFrame({
    "Semana": [f"Sem {i}" for i in range(1, 5)],
    "CSAT (%)": np.random.uniform(75, 95, 4).round(2)
})

custos = pd.DataFrame({
    "Modal": ["Rodoviário", "Aéreo", "Marítimo", "Ferroviário"],
    "Custo (R$ mil)": np.random.randint(200, 800, 4)
})

# -------------------------------
# 3. KPIs gerais
# -------------------------------
otif_atual = otif["OTIF (%)"].iloc[-1]
otif_anterior = otif["OTIF (%)"].iloc[-2]
csat_atual = csat["CSAT (%)"].iloc[-1]
tickets_media = tickets_semana["Tickets"].mean().round(1)
custo_total = custos["Custo (R$ mil)"].sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("🚛 OTIF Atual", f"{otif_atual:.1f}%", f"{otif_atual - otif_anterior:+.1f}% vs mês anterior")
col2.metric("📞 CSAT Atual", f"{csat_atual:.1f}%")
col3.metric("🎫 Tickets (média diária)", f"{tickets_media}")
col4.metric("💰 Custo Logístico Total", f"R$ {custo_total:,.0f} mil")

st.divider()

# -------------------------------
# 4. Gráficos de performance
# -------------------------------
col1, col2 = st.columns((2, 1))

# OTIF mensal
with col1:
    st.subheader("📈 Evolução Mensal do OTIF")
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot(otif["Mês"], otif["OTIF (%)"], marker="o", color="#3498db", linewidth=2)
    ax.axhline(95, color="green", linestyle="--", linewidth=1, label="Meta 95%")
    ax.set_ylim(80, 100)
    ax.set_ylabel("OTIF (%)")
    ax.legend(loc="lower right")
    ax.grid(True, linestyle="--", alpha=0.6)
    st.pyplot(fig, use_container_width=True)

# Motivos de falha OTIF
with col2:
    st.subheader("❌ Principais Motivos de Não OTIF")
    fig2, ax2 = plt.subplots(figsize=(3.5, 3))
    ax2.barh(motivos["Motivo"], motivos["Ocorrências"], color="#e74c3c")
    ax2.set_xlabel("Ocorrências")
    ax2.invert_yaxis()
    st.pyplot(fig2, use_container_width=True)

st.divider()

# -------------------------------
# 5. Indicadores semanais
# -------------------------------
col3, col4, col5 = st.columns(3)

# Tickets semanais
with col3:
    st.subheader("🎫 Tickets - Última Semana")
    st.bar_chart(tickets_semana.set_index("Dia"), use_container_width=True)

# CSAT semanal
with col4:
    st.subheader("😊 CSAT Semanal (%)")
    st.line_chart(csat.set_index("Semana"), use_container_width=True)

# Custo por modal
with col5:
    st.subheader("🚚 Custo Logístico por Modal (%)")
    fig3, ax3 = plt.subplots(figsize=(3.2, 3))
    ax3.pie(
        custos["Custo (R$ mil)"],
        labels=custos["Modal"],
        autopct="%1.1f%%",
        startangle=90,
        colors=["#3498db", "#e67e22", "#2ecc71", "#9b59b6"]
    )
    ax3.axis("equal")
    st.pyplot(fig3, use_container_width=True)

st.divider()

# -------------------------------
# 6. Storytelling / conclusões
# -------------------------------
tendencia = "queda" if otif_atual < otif_anterior else "alta"
principal_motivo = motivos.iloc[0, 0]

st.markdown(f"""
### 💬 Análise Executiva — Novembro 2024

- O **OTIF** encerrou o mês em **{otif_atual:.1f}%**, indicando {tendencia} em relação a outubro.  
  A meta de **95%** foi **{ 'atingida ✅' if otif_atual >= 95 else 'não atingida ⚠️' }**.
- O principal motivo de não conformidade continua sendo **{principal_motivo}**, responsável por {motivos.iloc[0,1]/motivos["Ocorrências"].sum()*100:.1f}% das falhas.
- O **volume médio diário de tickets ({tickets_media})** segue estável, com **CSAT de {csat_atual:.1f}%**, refletindo boa recuperação operacional.
- O **custo logístico total** somou **R$ {custo_total:,.0f} mil**, com maior peso no modal **Rodoviário**.
- Recomenda-se priorizar **parcerias de transporte mais confiáveis** e **melhorar previsão de demanda** para reduzir atrasos.
""")