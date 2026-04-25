import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from config import DB_PATH
from ingest_datajud import main as atualizar_base

st.set_page_config(page_title="Radar Jurídico PRO+", layout="wide")


@st.cache_data
def carregar_dados() -> pd.DataFrame:
    engine = create_engine(f"sqlite:///{DB_PATH}")
    df = pd.read_sql("SELECT * FROM ocorrencias", engine)

    if not df.empty:
        df["data_evento"] = pd.to_datetime(df["data_evento"], errors="coerce")

        if "urgencia" in df.columns:
            df["urgencia"] = pd.to_numeric(df["urgencia"], errors="coerce").fillna(0).astype(int)
            df["status_visual"] = df["urgencia"].apply(
                lambda x: "Urgente" if x == 1 else "Normal"
            )
        else:
            df["urgencia"] = 0
            df["status_visual"] = "Normal"

    return df


def calcular_score(df_area: pd.DataFrame) -> int:
    total = len(df_area)
    urgentes = len(df_area[df_area["urgencia"] == 1])
    score = (total * 10) + (urgentes * 20)
    return min(score, 100)


def status_mercado(score: int) -> str:
    if score >= 80:
        return "Mercado aquecido"
    if score >= 50:
        return "Mercado moderado"
    return "Mercado frio"


def sugestao_marketing(area: str) -> str:
    if area == "Bancário":
        return "Criar campanha focada em busca e apreensão, revisão contratual e juros abusivos."
    if area == "Criminal":
        return "Criar campanha focada em atendimento urgente, flagrante e audiência de custódia."
    if area == "Consumidor":
        return "Criar campanha focada em negativação indevida, cobrança abusiva e defesa do consumidor."
    if area == "Trabalhista":
        return "Criar campanha focada em demissão, verbas rescisórias e direitos trabalhistas."
    if area == "Cível":
        return "Criar campanha focada em execução, cobrança, despejo e medidas urgentes."
    return "Criar conteúdo educativo e testar campanhas segmentadas."


def gerar_titulo_anuncio(area: str) -> str:
    if area == "Bancário":
        return "Seu veículo pode ser apreendido? Entenda o que fazer."
    if area == "Criminal":
        return "Precisa de advogado urgente? Saiba como agir agora."
    if area == "Consumidor":
        return "Nome negativado ou cobrança abusiva? Saiba seus direitos."
    if area == "Trabalhista":
        return "Foi demitido ou teve problema trabalhista? Entenda seus direitos."
    if area == "Cível":
        return "Recebeu cobrança, execução ou ameaça de despejo? Saiba como agir."
    return "Entenda seus direitos e fale com um advogado."


def gerar_descricao_anuncio(area: str) -> str:
    if area == "Bancário":
        return "Análise de busca e apreensão, revisão de contrato e financiamento de veículo."
    if area == "Criminal":
        return "Atendimento rápido em casos urgentes, flagrante e audiência de custódia."
    if area == "Consumidor":
        return "Orientação sobre negativação indevida, cobranças abusivas e direitos do consumidor."
    if area == "Trabalhista":
        return "Atuação em rescisão, verbas trabalhistas e defesa de direitos."
    if area == "Cível":
        return "Atuação em cobrança, execução, despejo e conflitos cíveis."
    return "Atendimento jurídico com análise estratégica do caso."


def gerar_mensagem_whatsapp(area: str) -> str:
    if area == "Bancário":
        return "Olá, preciso de orientação sobre financiamento, busca e apreensão ou revisão contratual."
    if area == "Criminal":
        return "Olá, preciso de orientação jurídica urgente na área criminal."
    if area == "Consumidor":
        return "Olá, preciso de orientação sobre cobrança abusiva ou negativação indevida."
    if area == "Trabalhista":
        return "Olá, preciso de orientação sobre um problema trabalhista."
    if area == "Cível":
        return "Olá, preciso de orientação sobre uma demanda cível."
    return "Olá, preciso de orientação jurídica."


def gerar_palavras_chave(area: str) -> str:
    if area == "Bancário":
        return "\n".join([
            "\"advogado busca e apreensão\"",
            "\"revisão de financiamento\"",
            "\"juros abusivos veículo\"",
            "\"advogado financiamento atrasado\"",
        ])
    if area == "Criminal":
        return "\n".join([
            "\"advogado criminal urgente\"",
            "\"advogado flagrante\"",
            "\"audiência de custódia advogado\"",
            "\"defesa criminal urgente\"",
        ])
    if area == "Consumidor":
        return "\n".join([
            "\"negativação indevida advogado\"",
            "\"cobrança abusiva advogado\"",
            "\"direito do consumidor cobrança\"",
            "\"nome negativado indevidamente\"",
        ])
    if area == "Trabalhista":
        return "\n".join([
            "\"advogado trabalhista\"",
            "\"demissão direitos\"",
            "\"verbas rescisórias advogado\"",
            "\"processo trabalhista advogado\"",
        ])
    if area == "Cível":
        return "\n".join([
            "\"advogado execução\"",
            "\"advogado cobrança\"",
            "\"advogado despejo\"",
            "\"ação cível urgente\"",
        ])
    return "\"advogado especialista\""


def badge_status(score: int) -> str:
    if score >= 80:
        return "🔥 Alta oportunidade"
    if score >= 50:
        return "⚠️ Oportunidade moderada"
    return "❄️ Oportunidade baixa"


def fonte_atual(df: pd.DataFrame) -> str:
    if df.empty or "fonte" not in df.columns:
        return "DESCONHECIDA"

    fontes = df["fonte"].dropna().astype(str).unique().tolist()

    if "DATAJUD" in fontes:
        return "DATAJUD"
    if "MOCK" in fontes:
        return "MOCK"
    return fontes[0] if fontes else "DESCONHECIDA"


# =========================
# ESTILO
# =========================
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 2.7rem;
        font-weight: 800;
        margin-bottom: 0.3rem;
        letter-spacing: -0.5px;
    }

    .subtitle {
        color: #94a3b8;
        font-size: 1rem;
        margin-bottom: 1.2rem;
    }

    .premium-card {
        background: linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0.015));
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 18px;
        padding: 18px;
        box-shadow: 0 8px 22px rgba(0,0,0,0.18);
        height: 100%;
    }

    .premium-card h4 {
        margin: 0 0 8px 0;
        font-size: 0.95rem;
        color: #94a3b8;
        font-weight: 600;
    }

    .premium-card .value {
        font-size: 2rem;
        font-weight: 800;
        line-height: 1.1;
        color: #f8fafc;
    }

    .section-title {
        font-size: 1.35rem;
        font-weight: 800;
        margin-top: 1rem;
        margin-bottom: 0.8rem;
    }

    .insight-box {
        background: linear-gradient(135deg, rgba(16,185,129,0.12), rgba(59,130,246,0.08));
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 18px;
        padding: 18px;
        margin-bottom: 12px;
    }

    .info-box {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 18px;
        padding: 18px;
        margin-bottom: 12px;
    }

    .small-muted {
        color: #94a3b8;
        font-size: 0.92rem;
    }

    .badge {
        display: inline-block;
        padding: 8px 12px;
        border-radius: 999px;
        font-size: 0.9rem;
        font-weight: 700;
        margin-right: 8px;
    }

    .badge-mock {
        background: rgba(245, 158, 11, 0.18);
        color: #fbbf24;
        border: 1px solid rgba(245, 158, 11, 0.35);
    }

    .badge-real {
        background: rgba(16, 185, 129, 0.18);
        color: #34d399;
        border: 1px solid rgba(16, 185, 129, 0.35);
    }

    .toolbar-box {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 18px;
        flex-wrap: wrap;
    }
</style>
""", unsafe_allow_html=True)

# =========================
# TOPO
# =========================
st.markdown('<div class="main-title">Radar Jurídico PRO+</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Painel estratégico para monitorar áreas jurídicas, identificar oportunidades e sugerir ações comerciais com base em dados.</div>',
    unsafe_allow_html=True
)

# =========================
# BOTÃO DE ATUALIZAÇÃO
# =========================
toolbar_col1, toolbar_col2 = st.columns([1, 1])

with toolbar_col1:
    if st.button("Atualizar agora"):
        try:
            atualizar_base()
            st.cache_data.clear()
            st.success("Base atualizada com sucesso.")
            st.rerun()
        except Exception as e:
            st.error(f"Erro ao atualizar a base: {e}")

# =========================
# DADOS
# =========================
df = carregar_dados()

if df.empty:
    st.warning("Nenhum dado encontrado no banco. Rode primeiro: python ingest_datajud.py")
    st.stop()

with toolbar_col2:
    fonte = fonte_atual(df)
    if fonte == "DATAJUD":
        st.markdown('<span class="badge badge-real">Fonte atual: DATAJUD</span>', unsafe_allow_html=True)
    elif fonte == "MOCK":
        st.markdown('<span class="badge badge-mock">Fonte atual: MOCK</span>', unsafe_allow_html=True)
    else:
        st.markdown(f'<span class="badge badge-mock">Fonte atual: {fonte}</span>', unsafe_allow_html=True)

# =========================
# FILTROS
# =========================
f1, f2 = st.columns(2)

with f1:
    cidades = ["Todas"] + sorted(df["cidade"].dropna().astype(str).unique().tolist())
    cidade_escolhida = st.selectbox("Cidade", cidades)

with f2:
    areas = ["Todas"] + sorted(df["area"].dropna().astype(str).unique().tolist())
    area_escolhida = st.selectbox("Área", areas)

df_filtrado = df.copy()

if cidade_escolhida != "Todas":
    df_filtrado = df_filtrado[df_filtrado["cidade"] == cidade_escolhida]

if area_escolhida != "Todas":
    df_filtrado = df_filtrado[df_filtrado["area"] == area_escolhida]

# =========================
# MÉTRICAS
# =========================
total_processos = len(df_filtrado)
urgentes = len(df_filtrado[df_filtrado["urgencia"] == 1])
areas_ativas = df_filtrado["area"].nunique()
cidades_ativas = df_filtrado["cidade"].nunique()

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="premium-card">
        <h4>Total de ocorrências</h4>
        <div class="value">{total_processos}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="premium-card">
        <h4>Ocorrências urgentes</h4>
        <div class="value">{urgentes}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="premium-card">
        <h4>Áreas ativas</h4>
        <div class="value">{areas_ativas}</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="premium-card">
        <h4>Cidades ativas</h4>
        <div class="value">{cidades_ativas}</div>
    </div>
    """, unsafe_allow_html=True)

if urgentes > 0:
    st.warning(f"Existem {urgentes} ocorrências urgentes. Isso pode indicar oportunidade imediata de atuação.")

# =========================
# BLOCOS ANALÍTICOS
# =========================
left, right = st.columns(2)

with left:
    st.markdown('<div class="section-title">Volume por área</div>', unsafe_allow_html=True)
    volume_area = (
        df_filtrado.groupby("area")
        .size()
        .reset_index(name="quantidade")
        .sort_values("quantidade", ascending=False)
    )
    st.dataframe(volume_area, width="stretch", hide_index=True)

with right:
    st.markdown('<div class="section-title">Urgência por área</div>', unsafe_allow_html=True)
    urgencia_area = (
        df_filtrado[df_filtrado["urgencia"] == 1]
        .groupby("area")
        .size()
        .reset_index(name="urgentes")
        .sort_values("urgentes", ascending=False)
    )
    if urgencia_area.empty:
        st.info("Nenhuma ocorrência urgente no filtro atual.")
    else:
        st.dataframe(urgencia_area, width="stretch", hide_index=True)

st.markdown('<div class="section-title">Volume por tipo de ação</div>', unsafe_allow_html=True)
volume_tipo = (
    df_filtrado.groupby(["area", "assunto"])
    .size()
    .reset_index(name="quantidade")
    .sort_values("quantidade", ascending=False)
)
st.dataframe(volume_tipo, width="stretch", hide_index=True)

# =========================
# OPORTUNIDADES
# =========================
st.markdown('<div class="section-title">Nível de oportunidade por área</div>', unsafe_allow_html=True)

oportunidades = []

for area, grupo in df_filtrado.groupby("area"):
    score = calcular_score(grupo)
    oportunidades.append({
        "area": area,
        "quantidade": len(grupo),
        "score": score,
        "status_mercado": status_mercado(score),
        "badge": badge_status(score)
    })

df_oportunidades = pd.DataFrame(oportunidades)

if not df_oportunidades.empty:
    df_oportunidades = df_oportunidades.sort_values("score", ascending=False)
    st.dataframe(
        df_oportunidades[["area", "quantidade", "score", "status_mercado"]],
        width="stretch",
        hide_index=True
    )

    st.markdown('<div class="section-title">Ranking visual</div>', unsafe_allow_html=True)
    for _, row in df_oportunidades.iterrows():
        st.markdown(f"**{row['area']}** — Score: {row['score']} — {row['badge']}")
        st.progress(int(row["score"]) / 100)

    top_area_row = df_oportunidades.iloc[0]
    top_area = top_area_row["area"]
    top_score = int(top_area_row["score"])
    top_quantidade = int(top_area_row["quantidade"])

    i1, i2 = st.columns(2)

    with i1:
        st.markdown('<div class="section-title">Insights automáticos</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="insight-box">
            <strong>Área com maior oportunidade:</strong> {top_area}<br>
            <strong>Volume:</strong> {top_quantidade}<br>
            <strong>Score:</strong> {top_score}<br>
            <strong>Status:</strong> {badge_status(top_score)}
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="info-box">
            <strong>Sugestão estratégica</strong><br><br>
            <span class="small-muted">{sugestao_marketing(top_area)}</span>
        </div>
        """, unsafe_allow_html=True)

    with i2:
        st.markdown('<div class="section-title">Resumo executivo</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="info-box">
            <strong>Área líder:</strong> {top_area}<br>
            <strong>Score:</strong> {top_score}<br>
            <strong>Quantidade:</strong> {top_quantidade}<br>
            <strong>Cidade filtrada:</strong> {cidade_escolhida}<br>
            <strong>Foco recomendado:</strong> campanha + conteúdo + WhatsApp
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Alerta de mercado</div>', unsafe_allow_html=True)
    if top_score >= 80:
        st.error(f"Alta oportunidade detectada em {top_area} — momento ideal para campanhas mais fortes.")
    elif top_score >= 50:
        st.warning(f"{top_area} em crescimento — bom momento para testar campanhas.")
    else:
        st.info("Mercado estável — focar em conteúdo e posicionamento.")

    g1, g2 = st.columns(2)

    with g1:
        st.markdown('<div class="section-title">Evolução temporal</div>', unsafe_allow_html=True)
        evolucao_base = df_filtrado.dropna(subset=["data_evento"]).copy()
        if not evolucao_base.empty:
            evolucao_base["dia"] = evolucao_base["data_evento"].dt.date
            evolucao = (
                evolucao_base.groupby("dia")
                .size()
                .reset_index(name="quantidade")
                .sort_values("dia")
                .set_index("dia")
            )
            st.line_chart(evolucao)
        else:
            st.info("Sem dados suficientes para gráfico temporal.")

    with g2:
        st.markdown('<div class="section-title">Distribuição por cidade</div>', unsafe_allow_html=True)
        por_cidade = (
            df_filtrado.groupby("cidade")
            .size()
            .reset_index(name="quantidade")
            .sort_values("quantidade", ascending=False)
        )
        if not por_cidade.empty:
            st.bar_chart(por_cidade.set_index("cidade"))
        else:
            st.info("Sem dados suficientes para gráfico por cidade.")

    st.markdown('<div class="section-title">Kit de campanha automática</div>', unsafe_allow_html=True)

    k1, k2 = st.columns(2)

    with k1:
        st.markdown("**Título**")
        st.code(gerar_titulo_anuncio(top_area), language="text")

        st.markdown("**Descrição sugerida**")
        st.code(gerar_descricao_anuncio(top_area), language="text")

        st.markdown("**Mensagem sugerida para WhatsApp**")
        st.code(gerar_mensagem_whatsapp(top_area), language="text")

    with k2:
        st.markdown("**Palavras-chave sugeridas**")
        st.code(gerar_palavras_chave(top_area), language="text")

        st.markdown("**Estratégia sugerida**")
        st.code(
            f"Área prioritária: {top_area}\n"
            f"Score: {top_score}\n"
            f"Ação recomendada: {sugestao_marketing(top_area)}",
            language="text"
        )

    st.markdown('<div class="section-title">Gerador de campanha completa</div>', unsafe_allow_html=True)

    if st.button("Gerar campanha agora"):
        st.success("Campanha pronta:")
        st.code(
            f"""
TÍTULO:
{gerar_titulo_anuncio(top_area)}

DESCRIÇÃO:
{gerar_descricao_anuncio(top_area)}

PALAVRAS-CHAVE:
{gerar_palavras_chave(top_area)}

ESTRATÉGIA:
{sugestao_marketing(top_area)}

WHATSAPP:
{gerar_mensagem_whatsapp(top_area)}
""".strip(),
            language="text"
        )

# =========================
# EXPORTAÇÃO
# =========================
st.markdown('<div class="section-title">Exportação</div>', unsafe_allow_html=True)

e1, e2 = st.columns(2)

with e1:
    csv_base = df_filtrado.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Baixar base filtrada",
        data=csv_base,
        file_name="radar_juridico_base.csv",
        mime="text/csv"
    )

with e2:
    if not df_oportunidades.empty:
        csv_oportunidades = df_oportunidades.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Baixar ranking de oportunidades",
            data=csv_oportunidades,
            file_name="ranking_oportunidades.csv",
            mime="text/csv"
        )

# =========================
# BASE COMPLETA
# =========================
st.markdown('<div class="section-title">Base completa</div>', unsafe_allow_html=True)

colunas_exibir = [
    "data_evento",
    "tribunal",
    "classe",
    "assunto",
    "area",
    "cidade",
    "orgao_julgador",
    "status_visual",
    "fonte",
]

colunas_existentes = [c for c in colunas_exibir if c in df_filtrado.columns]

st.dataframe(
    df_filtrado[colunas_existentes].sort_values("data_evento", ascending=False),
    width="stretch",
    hide_index=True
)