import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import time

# ================================================================
# --- CONFIGURACIÓN E INICIO ---
# ================================================================
st.set_page_config(page_title="Pokédex Global Dashboard", layout="wide", initial_sidebar_state="collapsed")

# --- Estilo personalizado ---
st.markdown("""
    <style>
        /* Fondo de todo */
        .stApp {
            background-color: #0E1117;
            color: #FAFAFA;
        }

        /* Títulos */
        h1, h2, h3 {
            color: #FFD700;
            text-shadow: 2px 2px 4px #000000;
        }

        /* Barras laterales */
        section[data-testid="stSidebar"] {
            background-color: #1E1E1E;
        }

        /* Tablas */
        .dataframe {
            color: #FAFAFA !important;
            background-color: #121212 !important;
        }

        /* Métricas */
        div[data-testid="stMetricValue"] {
            color: #FFD700;
            font-weight: bold;
        }

        /* Enlaces o textos resaltados */
        a {
            color: #FFD700 !important;
            text-decoration: none;
        }

        a:hover {
            color: #FFEE80 !important;
            text-decoration: underline;
        }

        /* Animación de bienvenida */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }

        .welcome-container {
            animation: fadeIn 1s ease-in;
            text-align: center;
            padding: 50px 20px;
        }

        .welcome-title {
            font-size: 4rem;
            color: #FFD700;
            text-shadow: 3px 3px 6px #000000;
            margin-bottom: 20px;
            animation: pulse 2s infinite;
        }

        .welcome-subtitle {
            font-size: 1.5rem;
            color: #FAFAFA;
            margin-bottom: 30px;
        }

        .pokeball {
            font-size: 5rem;
            animation: pulse 1.5s infinite;
            margin: 20px 0;
        }

        .feature-card {
            background: linear-gradient(135deg, #1E1E1E 0%, #2D2D2D 100%);
            border-radius: 15px;
            padding: 20px;
            margin: 10px;
            border: 2px solid #FFD700;
            animation: fadeIn 1.5s ease-in;
        }

        .start-button {
            background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
            color: #000;
            padding: 15px 40px;
            border-radius: 25px;
            font-size: 1.2rem;
            font-weight: bold;
            border: none;
            cursor: pointer;
            animation: pulse 2s infinite;
            margin-top: 30px;
        }
    </style>
""", unsafe_allow_html=True)

# ================================================================
# --- PANTALLA DE BIENVENIDA ---
# ================================================================
if 'mostrar_bienvenida' not in st.session_state:
    st.session_state.mostrar_bienvenida = True

if st.session_state.mostrar_bienvenida:
    st.markdown("""
        <div class="welcome-container">
            <div class="pokeball">⚡🎮⚡</div>
            <h1 class="welcome-title">¡Bienvenido a la Pokédex Global!</h1>
            <p class="welcome-subtitle">Tu portal interactivo para explorar el mundo Pokémon</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Características en columnas
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="feature-card">
                <h3 style="text-align: center;">📊 Análisis Completo</h3>
                <p style="text-align: center;">Explora estadísticas detalladas de todos los Pokémon</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card">
                <h3 style="text-align: center;">🌍 Distribución Global</h3>
                <p style="text-align: center;">Descubre patrones geográficos y regionales</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="feature-card">
                <h3 style="text-align: center;">⚔️ Comparaciones</h3>
                <p style="text-align: center;">Compara y analiza tus Pokémon favoritos</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Botón para continuar
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🚀 ¡Comenzar Exploración!", type="primary", key="btn_start"):
            st.session_state.mostrar_bienvenida = False
            st.rerun()
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Información adicional
    st.markdown("""
        <div style="text-align: center; color: #888; font-size: 0.9rem;">
            <p>✨ 7 Dashboards Interactivos | 📈 Múltiples Visualizaciones | 🎯 Filtros Avanzados</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.stop()

# ================================================================
# --- DASHBOARD PRINCIPAL ---
# ================================================================

# --- Cargar datos ---
df = pd.read_csv("pokedex_enriquecida.csv")

# --- Encabezado principal ---
st.title("🎮 Pokédex Global Dashboard - Análisis Avanzado")
st.markdown("""
Explora en profundidad la fuerza, distribución y estadísticas de todos los Pokémon del dataset.  
Usa los filtros a la izquierda para descubrir patrones por **tipo, país o nivel de poder total**.
""")

# Botón para volver a la bienvenida
if st.button("🏠 Volver a Inicio"):
    st.session_state.mostrar_bienvenida = True
    st.rerun()

# ================================================================
# --- PESTAÑAS DE NAVEGACIÓN ---
# ================================================================
tabs = st.tabs([
    "📊 Overview",
    "⚔️ Combate", 
    "🌎 Geografía", 
    "📈 Estadísticas",
    "🔬 Evolutivo",
    "🎯 Comparador",
    "🏆 Rankings"
])

# ================================================================
# --- BARRA LATERAL ---
# ================================================================
st.sidebar.title("⚙️ Controles")

# Filtros
paises = st.sidebar.multiselect("🌍 País:", sorted(df['País'].unique()), default=df['País'].unique())
tipos = st.sidebar.multiselect("🔥 Tipo:", sorted(df['Tipo'].unique()), default=df['Tipo'].unique())
rango_total = st.sidebar.slider("🎯 Rango Total", int(df['Total'].min()), int(df['Total'].max()), (int(df['Total'].min()), int(df['Total'].max())))

# Aplicar filtros
filtro = (df['País'].isin(paises)) & (df['Tipo'].isin(tipos)) & (df['Total'].between(rango_total[0], rango_total[1]))
df_filtrado = df[filtro]

# ================================================================
# --- DASHBOARD 0: Overview General ---
# ================================================================
with tabs[0]:
    st.header("📊 Overview General de Pokémon")
    
    # Métricas principales en 5 columnas
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.metric("Total Pokémon", len(df_filtrado))
    with col2:
        st.metric("Tipos Únicos", df_filtrado['Tipo'].nunique())
    with col3:
        st.metric("Países", df_filtrado['País'].nunique())
    with col4:
        st.metric("Poder Promedio", f"{df_filtrado['Total'].mean():.0f}")
    with col5:
        st.metric("Poder Máximo", f"{df_filtrado['Total'].max()}")
    
    st.markdown("---")
    
    # Dos columnas para gráficos
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribución de tipos
        tipo_counts = df_filtrado['Tipo'].value_counts().reset_index()
        tipo_counts.columns = ['Tipo', 'Cantidad']
        fig_tipos = px.pie(
            tipo_counts, 
            values='Cantidad', 
            names='Tipo',
            title="🔥 Distribución de Tipos de Pokémon",
            hole=0.4
        )
        st.plotly_chart(fig_tipos, config={'displayModeBar': False}, use_container_width=True)
        
    with col2:
        # Top 10 países con más Pokémon
        pais_counts = df_filtrado['País'].value_counts().head(10).reset_index()
        pais_counts.columns = ['País', 'Cantidad']
        fig_paises = px.bar(
            pais_counts,
            x='Cantidad',
            y='País',
            orientation='h',
            title="🌍 Top 10 Países con más Pokémon",
            color='Cantidad',
            color_continuous_scale='viridis'
        )
        st.plotly_chart(fig_paises, config={'displayModeBar': False}, use_container_width=True)
    
    # Distribución de poder total
    st.subheader("📊 Distribución del Poder Total")
    fig_dist = px.histogram(
        df_filtrado,
        x='Total',
        nbins=50,
        title="Distribución de Poder Total de Pokémon",
        color_discrete_sequence=['#FF6B6B']
    )
    fig_dist.add_vline(
        x=df_filtrado['Total'].mean(), 
        line_dash="dash", 
        line_color="green",
        annotation_text=f"Media: {df_filtrado['Total'].mean():.0f}",
        annotation_position="top"
    )
    fig_dist.add_vline(
        x=df_filtrado['Total'].median(), 
        line_dash="dash", 
        line_color="blue",
        annotation_text=f"Mediana: {df_filtrado['Total'].median():.0f}",
        annotation_position="bottom right"
    )
    fig_dist.update_layout(
        xaxis_title="Poder Total",
        yaxis_title="Cantidad de Pokémon",
        showlegend=False
    )
    st.plotly_chart(fig_dist, config={'displayModeBar': False}, use_container_width=True)
    
    # Radar chart promedio por tipo
    st.subheader("🎯 Perfil Promedio de Estadísticas por Tipo")
    tipo_seleccionado = st.selectbox("Selecciona un tipo para ver su perfil:", sorted(df_filtrado['Tipo'].unique()))
    df_tipo = df_filtrado[df_filtrado['Tipo'] == tipo_seleccionado]
    
    stats_cols = ['HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad']
    promedios = df_tipo[stats_cols].mean()
    
    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
        r=promedios.values,
        theta=stats_cols,
        fill='toself',
        name=tipo_seleccionado
    ))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, df_filtrado[stats_cols].max().max()])),
        title=f"Perfil de {tipo_seleccionado}"
    )
    st.plotly_chart(fig_radar, config={'displayModeBar': False}, use_container_width=True)

# ================================================================
# --- DASHBOARD 1: Explorador de Combate ---
# ================================================================
with tabs[1]:
    st.header("⚔️ Explorador de Combate Pokémon")

    # KPIs
    col1, col2, col3, col4 = st.columns(4)
    pokemon_fuerte = df_filtrado.loc[df_filtrado['Total'].idxmax()]
    pokemon_debil = df_filtrado.loc[df_filtrado['Total'].idxmin()]
    
    col1.metric("Pokémon más fuerte", pokemon_fuerte['Nombre'], f"{pokemon_fuerte['Total']} pts")
    col2.metric("Pokémon más débil", pokemon_debil['Nombre'], f"{pokemon_debil['Total']} pts")
    col3.metric("Promedio de Total", f"{df_filtrado['Total'].mean():.1f}")
    col4.metric("Desviación Estándar", f"{df_filtrado['Total'].std():.1f}")

    # Dos columnas para gráficos
    col1, col2 = st.columns(2)
    
    with col1:
        # Gráfico de dispersión Ataque vs Defensa
        fig_scatter = px.scatter(
            df_filtrado,
            x='Ataque',
            y='Defensa',
            color='Tipo',
            hover_name='Nombre',
            size='Total',
            title="⚔️ Ataque vs Defensa (por Tipo)",
            hover_data=['País', 'HP', 'Velocidad']
        )
        st.plotly_chart(fig_scatter, config={'displayModeBar': False}, use_container_width=True)
    
    with col2:
        # Ataque Especial vs Defensa Especial
        fig_scatter2 = px.scatter(
            df_filtrado,
            x='Sp. Atk',
            y='Sp. Def',
            color='Tipo',
            hover_name='Nombre',
            size='Total',
            title="✨ Ataque Especial vs Defensa Especial",
            hover_data=['País', 'HP', 'Velocidad']
        )
        st.plotly_chart(fig_scatter2, config={'displayModeBar': False}, use_container_width=True)

    # Histogramas de estadísticas
    st.subheader("📊 Distribución de Estadísticas")
    stat_seleccionada = st.selectbox("Selecciona una estadística:", ['HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad'])
    
    fig_hist = px.histogram(
        df_filtrado,
        x=stat_seleccionada,
        nbins=30,
        color="Tipo",
        title=f"Distribución de {stat_seleccionada} por Tipo",
        marginal="box"
    )
    st.plotly_chart(fig_hist, config={'displayModeBar': False}, use_container_width=True)
    
    # Box plots comparativos
    st.subheader("📦 Comparación de Estadísticas por Tipo")
    fig_box = px.box(
        df_filtrado,
        x='Tipo',
        y=stat_seleccionada,
        color='Tipo',
        title=f"Distribución de {stat_seleccionada} por Tipo (Box Plot)"
    )
    st.plotly_chart(fig_box, config={'displayModeBar': False}, use_container_width=True)

    # Tabla interactiva
    st.subheader("📋 Tabla de Pokémon Filtrados")
    st.dataframe(df_filtrado, width='stretch')

    # Botón de descarga
    st.download_button(
        label="💾 Descargar datos filtrados (CSV)",
        data=df_filtrado.to_csv(index=False).encode('utf-8'),
        file_name='pokemon_filtrado.csv',
        mime='text/csv'
    )

# ================================================================
# --- DASHBOARD 2: Geografía Pokémon ---
# ================================================================
with tabs[2]:
    st.header("🌎 Geografía Pokémon")

    # Promedio de Total por país
    paises_total = df_filtrado.groupby("País", as_index=False)['Total'].mean().sort_values('Total', ascending=False)

    # Mapa
    fig_mapa = px.choropleth(
        paises_total,
        locations="País",
        locationmode="country names",
        color="Total",
        color_continuous_scale="RdYlGn",
        title="🌍 Fuerza Promedio de Pokémon por País"
    )
    st.plotly_chart(fig_mapa, config={'displayModeBar': False}, use_container_width=True)

    col1, col2 = st.columns(2)
    
    with col1:
        # Top países por poder promedio
        st.subheader("🏆 Top 10 Países por Poder Promedio")
        top_paises = paises_total.head(10)
        fig_top = px.bar(
            top_paises,
            x='Total',
            y='País',
            orientation='h',
            color='Total',
            color_continuous_scale='viridis',
            title="Países con Pokémon más Fuertes"
        )
        st.plotly_chart(fig_top, config={'displayModeBar': False}, use_container_width=True)
    
    with col2:
        # Cantidad de Pokémon por país
        st.subheader("📊 Cantidad de Pokémon por País")
        paises_count = df_filtrado['País'].value_counts().head(10).reset_index()
        paises_count.columns = ['País', 'Cantidad']
        fig_count = px.bar(
            paises_count,
            x='Cantidad',
            y='País',
            orientation='h',
            color='Cantidad',
            color_continuous_scale='blues',
            title="Top 10 Países con más Pokémon"
        )
        st.plotly_chart(fig_count, config={'displayModeBar': False}, use_container_width=True)

    # Mejores Pokémon por país
    st.subheader("🏆 Mejores Pokémon por País")
    mejores_por_pais = df_filtrado.loc[df_filtrado.groupby("País")['Total'].idxmax()][["País", "Nombre", "Total", "Tipo", "Ataque", "Defensa"]]
    st.dataframe(mejores_por_pais, width='stretch')

    # Análisis detallado por país
    st.subheader("🔍 Análisis Detallado por País")
    pais_seleccionado = st.selectbox("Selecciona un país:", sorted(df_filtrado['País'].unique()))
    df_pais = df_filtrado[df_filtrado["País"] == pais_seleccionado]
    
    # Métricas del país
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Pokémon", len(df_pais))
    col2.metric("Poder Promedio", f"{df_pais['Total'].mean():.0f}")
    col3.metric("Tipo más común", df_pais['Tipo'].mode()[0] if len(df_pais) > 0 else "N/A")
    col4.metric("Pokémon más fuerte", df_pais.loc[df_pais['Total'].idxmax(), 'Nombre'] if len(df_pais) > 0 else "N/A")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribución de tipos
        fig_tipos = px.histogram(
            df_pais, 
            x="Tipo", 
            color="Tipo", 
            title=f"Distribución de Tipos en {pais_seleccionado}"
        )
        st.plotly_chart(fig_tipos, config={'displayModeBar': False}, use_container_width=True)
    
    with col2:
        # Estadísticas promedio
        stats_cols = ['HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad']
        promedios_pais = df_pais[stats_cols].mean()
        fig_stats = px.bar(
            x=stats_cols,
            y=promedios_pais.values,
            title=f"Estadísticas Promedio en {pais_seleccionado}",
            labels={'x': 'Estadística', 'y': 'Valor Promedio'},
            color=promedios_pais.values,
            color_continuous_scale='viridis'
        )
        st.plotly_chart(fig_stats, config={'displayModeBar': False}, use_container_width=True)

# ================================================================
# --- DASHBOARD 3: Estadísticas Globales ---
# ================================================================
with tabs[3]:
    st.header("📊 Estadísticas Globales de Pokémon")

    # Matriz de correlación
    st.subheader("🔗 Matriz de Correlación de Estadísticas")
    stats_cols = ['HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad', 'Total']
    corr = df_filtrado[stats_cols].corr()

    fig_corr = px.imshow(
        corr,
        text_auto='.2f',
        color_continuous_scale="RdBu_r",
        title="Matriz de Correlación de Estadísticas",
        aspect="auto"
    )
    st.plotly_chart(fig_corr, config={'displayModeBar': False}, use_container_width=True)

    # Promedios por tipo
    st.subheader("📈 Promedio de estadísticas por Tipo")
    promedio_tipo = df_filtrado.groupby('Tipo')[stats_cols].mean().reset_index()
    fig_promedio = px.bar(
        promedio_tipo.melt(id_vars='Tipo', var_name='Estadística', value_name='Valor'),
        x='Tipo',
        y='Valor',
        color='Estadística',
        title="Promedio de Estadísticas por Tipo de Pokémon",
        barmode='group'
    )
    st.plotly_chart(fig_promedio, config={'displayModeBar': False}, use_container_width=True)

    col1, col2 = st.columns(2)
    
    with col1:
        # Velocidad vs Defensa
        st.subheader("⚡ Velocidad vs Defensa")
        fig_speed_def = px.scatter(
            df_filtrado,
            x="Velocidad",
            y="Defensa",
            color="Tipo",
            size="Total",
            hover_name="Nombre",
            title="Velocidad vs Defensa por Tipo"
        )
        st.plotly_chart(fig_speed_def, config={'displayModeBar': False}, use_container_width=True)
    
    with col2:
        # HP vs Total
        st.subheader("❤️ HP vs Poder Total")
        fig_hp_total = px.scatter(
            df_filtrado,
            x="HP",
            y="Total",
            color="Tipo",
            hover_name="Nombre",
            title="HP vs Poder Total"
        )
        st.plotly_chart(fig_hp_total, config={'displayModeBar': False}, use_container_width=True)

    # Heatmap de estadísticas por tipo
    st.subheader("🌡️ Heatmap de Estadísticas Promedio por Tipo")
    stats_por_tipo = df_filtrado.groupby('Tipo')[['HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad']].mean()
    fig_heatmap = px.imshow(
        stats_por_tipo.T,
        labels=dict(x="Tipo", y="Estadística", color="Valor"),
        x=stats_por_tipo.index,
        y=stats_por_tipo.columns,
        color_continuous_scale="YlOrRd",
        aspect="auto",
        text_auto='.0f'
    )
    st.plotly_chart(fig_heatmap, config={'displayModeBar': False}, use_container_width=True)

# Continuaré con los otros dashboards en el siguiente mensaje debido al límite de caracteres...

# ================================================================
# --- DASHBOARD 4: Análisis Evolutivo ---
# ================================================================
with tabs[4]:
    st.header("🔬 Análisis Evolutivo de Pokémon")
    
    st.markdown("""
    Este dashboard analiza las tendencias y patrones en las estadísticas de Pokémon
    para identificar características evolutivas y de diseño.
    """)
    
    # Análisis de balance
    st.subheader("⚖️ Balance Ofensivo vs Defensivo")
    df_filtrado_copy = df_filtrado.copy()
    df_filtrado_copy['Poder_Ofensivo'] = df_filtrado_copy['Ataque'] + df_filtrado_copy['Sp. Atk']
    df_filtrado_copy['Poder_Defensivo'] = df_filtrado_copy['Defensa'] + df_filtrado_copy['Sp. Def']
    df_filtrado_copy['Balance'] = df_filtrado_copy['Poder_Ofensivo'] - df_filtrado_copy['Poder_Defensivo']
    
    fig_balance = px.scatter(
        df_filtrado_copy,
        x='Poder_Ofensivo',
        y='Poder_Defensivo',
        color='Tipo',
        size='Total',
        hover_name='Nombre',
        title="Balance Ofensivo vs Defensivo",
        hover_data=['Balance', 'Velocidad']
    )
    fig_balance.add_shape(
        type="line", line=dict(dash="dash", color="gray"),
        x0=0, y0=0, x1=400, y1=400
    )
    st.plotly_chart(fig_balance, config={'displayModeBar': False}, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Pokémon más ofensivos
        st.subheader("⚔️ Top 10 Pokémon Ofensivos")
        top_ofensivos = df_filtrado_copy.nlargest(10, 'Poder_Ofensivo')[['Nombre', 'Tipo', 'Poder_Ofensivo', 'Total']]
        st.dataframe(top_ofensivos, width='stretch')
    
    with col2:
        # Pokémon más defensivos
        st.subheader("🛡️ Top 10 Pokémon Defensivos")
        top_defensivos = df_filtrado_copy.nlargest(10, 'Poder_Defensivo')[['Nombre', 'Tipo', 'Poder_Defensivo', 'Total']]
        st.dataframe(top_defensivos, width='stretch')
    
    # Análisis de especializaciones
    st.subheader("🎯 Índices de Especialización")
    
    # Calcular índices
    df_filtrado_copy['Indice_Velocidad'] = df_filtrado_copy['Velocidad'] / df_filtrado_copy['Total'] * 100
    df_filtrado_copy['Indice_HP'] = df_filtrado_copy['HP'] / df_filtrado_copy['Total'] * 100
    df_filtrado_copy['Indice_Ataque'] = df_filtrado_copy['Ataque'] / df_filtrado_copy['Total'] * 100
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Más rápidos relativamente
        st.write("⚡ Más Rápidos (relativo a Total)")
        rapidos = df_filtrado_copy.nlargest(5, 'Indice_Velocidad')[['Nombre', 'Velocidad', 'Total', 'Indice_Velocidad']]
        st.dataframe(rapidos, width='stretch')
    
    with col2:
        # Mayor HP relativo
        st.write("❤️ Mayor HP (relativo a Total)")
        hp_alto = df_filtrado_copy.nlargest(5, 'Indice_HP')[['Nombre', 'HP', 'Total', 'Indice_HP']]
        st.dataframe(hp_alto, width='stretch')
    
    with col3:
        # Mayor ataque relativo
        st.write("⚔️ Mayor Ataque (relativo a Total)")
        ataque_alto = df_filtrado_copy.nlargest(5, 'Indice_Ataque')[['Nombre', 'Ataque', 'Total', 'Indice_Ataque']]
        st.dataframe(ataque_alto, width='stretch')
    
    # Distribución de tipos de combate
    st.subheader("🥊 Arquetipos de Combate")
    df_filtrado_copy['Arquetipo'] = 'Balanceado'
    df_filtrado_copy.loc[df_filtrado_copy['Balance'] > 50, 'Arquetipo'] = 'Ofensivo'
    df_filtrado_copy.loc[df_filtrado_copy['Balance'] < -50, 'Arquetipo'] = 'Defensivo'
    df_filtrado_copy.loc[df_filtrado_copy['Velocidad'] > df_filtrado_copy['Velocidad'].quantile(0.75), 'Arquetipo'] = 'Veloz'
    df_filtrado_copy.loc[df_filtrado_copy['HP'] > df_filtrado_copy['HP'].quantile(0.75), 'Arquetipo'] = 'Tanque'
    
    arquetipo_counts = df_filtrado_copy['Arquetipo'].value_counts().reset_index()
    arquetipo_counts.columns = ['Arquetipo', 'Cantidad']
    
    fig_arquetipos = px.pie(
        arquetipo_counts,
        values='Cantidad',
        names='Arquetipo',
        title="Distribución de Arquetipos de Combate",
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    st.plotly_chart(fig_arquetipos, config={'displayModeBar': False}, use_container_width=True)

# ================================================================
# --- DASHBOARD 5: Comparador de Pokémon ---
# ================================================================
with tabs[5]:
    st.header("🎯 Comparador de Pokémon")
    
    st.markdown("Compara hasta 4 Pokémon lado a lado para ver sus fortalezas y debilidades.")
    
    # Selector de Pokémon
    col1, col2, col3, col4 = st.columns(4)
    
    pokemon_list = sorted(df_filtrado['Nombre'].unique())
    
    with col1:
        pokemon1 = st.selectbox("Pokémon 1:", pokemon_list, index=0, key="poke1")
    with col2:
        pokemon2 = st.selectbox("Pokémon 2:", pokemon_list, index=min(1, len(pokemon_list)-1), key="poke2")
    with col3:
        pokemon3 = st.selectbox("Pokémon 3:", pokemon_list, index=min(2, len(pokemon_list)-1), key="poke3")
    with col4:
        pokemon4 = st.selectbox("Pokémon 4:", pokemon_list, index=min(3, len(pokemon_list)-1), key="poke4")
    
    pokemones_seleccionados = [pokemon1, pokemon2, pokemon3, pokemon4]
    df_comparacion = df_filtrado[df_filtrado['Nombre'].isin(pokemones_seleccionados)]
    
    # Tabla comparativa
    st.subheader("📊 Comparación de Estadísticas")
    cols_comparar = ['Nombre', 'Tipo', 'País', 'HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad', 'Total']
    st.dataframe(df_comparacion[cols_comparar].set_index('Nombre'), width='stretch')
    
    # Radar chart comparativo
    st.subheader("🎯 Comparación Visual")
    stats_cols = ['HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad']
    
    fig_radar_comp = go.Figure()
    
    colores = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    
    for idx, pokemon in enumerate(pokemones_seleccionados):
        pokemon_data = df_comparacion[df_comparacion['Nombre'] == pokemon]
        if not pokemon_data.empty:
            valores = pokemon_data[stats_cols].values[0]
            fig_radar_comp.add_trace(go.Scatterpolar(
                r=valores,
                theta=stats_cols,
                fill='toself',
                name=pokemon,
                line_color=colores[idx]
            ))
    
    fig_radar_comp.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, df_filtrado[stats_cols].max().max()])),
        showlegend=True,
        title="Comparación de Estadísticas Base"
    )
    st.plotly_chart(fig_radar_comp, config={'displayModeBar': False}, use_container_width=True)
    
    # Gráfico de barras comparativo
    st.subheader("📊 Comparación por Estadística")
    df_melt = df_comparacion[['Nombre'] + stats_cols].melt(id_vars='Nombre', var_name='Estadística', value_name='Valor')
    
    fig_bars = px.bar(
        df_melt,
        x='Estadística',
        y='Valor',
        color='Nombre',
        barmode='group',
        title="Comparación Detallada",
        color_discrete_sequence=colores
    )
    st.plotly_chart(fig_bars, config={'displayModeBar': False}, use_container_width=True)
    
    # Análisis de ventajas
    st.subheader("⚖️ Análisis de Ventajas")
    
    for stat in stats_cols:
        mejor_pokemon = df_comparacion.loc[df_comparacion[stat].idxmax(), 'Nombre']
        valor_max = df_comparacion[stat].max()
        st.write(f"**{stat}**: 🏆 {mejor_pokemon} ({valor_max})")

# ================================================================
# --- DASHBOARD 6: Rankings Avanzados ---
# ================================================================
with tabs[6]:
    st.header("🏆 Rankings Avanzados de Pokémon")
    
    # Tipo de ranking
    tipo_ranking = st.selectbox(
        "Selecciona el tipo de ranking:",
        ["Poder Total", "Estadística Individual", "Múltiples Criterios", "Por Tipo", "Por País"]
    )
    
    if tipo_ranking == "Poder Total":
        st.subheader("🏅 Top Pokémon por Poder Total")
        n_top = st.slider("Cantidad de Pokémon:", 5, 50, 20, key="slider_poder_total")
        
        top_pokemon = df_filtrado.nlargest(n_top, 'Total')
        
        fig_top = px.bar(
            top_pokemon,
            x='Total',
            y='Nombre',
            color='Tipo',
            orientation='h',
            title=f"Top {n_top} Pokémon más Poderosos",
            hover_data=['País', 'Ataque', 'Defensa', 'Velocidad']
        )
        st.plotly_chart(fig_top, config={'displayModeBar': False}, use_container_width=True)
        
        st.dataframe(top_pokemon[['Nombre', 'Tipo', 'País', 'HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad', 'Total']], width='stretch')
    
    elif tipo_ranking == "Estadística Individual":
        st.subheader("📊 Rankings por Estadística Individual")
        
        col1, col2 = st.columns([1, 3])
        
        with col1:
            stat_elegida = st.selectbox("Estadística:", ['HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad'])
            n_top = st.slider("Top N:", 5, 30, 15, key="slider_stat_ind")
        
        with col2:
            top_stat = df_filtrado.nlargest(n_top, stat_elegida)
            
            fig_stat = px.bar(
                top_stat,
                x=stat_elegida,
                y='Nombre',
                color='Tipo',
                orientation='h',
                title=f"Top {n_top} Pokémon en {stat_elegida}",
                hover_data=['País', 'Total']
            )
            st.plotly_chart(fig_stat, config={'displayModeBar': False}, use_container_width=True)
        
        # Tabla detallada
        st.dataframe(top_stat[['Nombre', 'Tipo', 'País', stat_elegida, 'Total']], width='stretch')
        
        # Comparación con promedios
        st.subheader(f"📈 Análisis de {stat_elegida}")
        col1, col2, col3 = st.columns(3)
        col1.metric("Máximo", f"{df_filtrado[stat_elegida].max()}")
        col2.metric("Promedio", f"{df_filtrado[stat_elegida].mean():.1f}")
        col3.metric("Mínimo", f"{df_filtrado[stat_elegida].min()}")
    
    elif tipo_ranking == "Múltiples Criterios":
        st.subheader("🎯 Ranking Personalizado Multi-Criterio")
        
        st.markdown("Crea tu propio ranking asignando pesos a diferentes estadísticas.")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            peso_hp = st.slider("Peso HP:", 0.0, 1.0, 0.2, key="peso_hp")
            peso_ataque = st.slider("Peso Ataque:", 0.0, 1.0, 0.3, key="peso_ataque")
        with col2:
            peso_defensa = st.slider("Peso Defensa:", 0.0, 1.0, 0.2, key="peso_defensa")
            peso_sp_atk = st.slider("Peso Sp. Atk:", 0.0, 1.0, 0.1, key="peso_sp_atk")
        with col3:
            peso_sp_def = st.slider("Peso Sp. Def:", 0.0, 1.0, 0.1, key="peso_sp_def")
            peso_velocidad = st.slider("Peso Velocidad:", 0.0, 1.0, 0.1, key="peso_velocidad")
        
        # Calcular score personalizado
        df_filtrado_copy2 = df_filtrado.copy()
        df_filtrado_copy2['Score_Personalizado'] = (
            df_filtrado_copy2['HP'] * peso_hp +
            df_filtrado_copy2['Ataque'] * peso_ataque +
            df_filtrado_copy2['Defensa'] * peso_defensa +
            df_filtrado_copy2['Sp. Atk'] * peso_sp_atk +
            df_filtrado_copy2['Sp. Def'] * peso_sp_def +
            df_filtrado_copy2['Velocidad'] * peso_velocidad
        )
        
        n_top = st.slider("Top N Pokémon:", 5, 30, 15, key="slider_multi_criterio")
        top_personalizado = df_filtrado_copy2.nlargest(n_top, 'Score_Personalizado')
        
        fig_personalizado = px.bar(
            top_personalizado,
            x='Score_Personalizado',
            y='Nombre',
            color='Tipo',
            orientation='h',
            title=f"Top {n_top} Pokémon según Criterio Personalizado",
            hover_data=['Total', 'País']
        )
        st.plotly_chart(fig_personalizado, config={'displayModeBar': False}, use_container_width=True)
        
        st.dataframe(top_personalizado[['Nombre', 'Tipo', 'País', 'HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad', 'Score_Personalizado', 'Total']], width='stretch')
    
    elif tipo_ranking == "Por Tipo":
        st.subheader("🔥 Rankings por Tipo de Pokémon")
        
        tipo_seleccionado = st.selectbox("Selecciona un tipo:", sorted(df_filtrado['Tipo'].unique()), key="select_tipo_ranking")
        df_tipo = df_filtrado[df_filtrado['Tipo'] == tipo_seleccionado]
        
        n_top = st.slider("Top N:", 5, 20, 10, key="slider_por_tipo")
        top_tipo = df_tipo.nlargest(n_top, 'Total')
        
        # Métricas del tipo
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Pokémon", len(df_tipo))
        col2.metric("Poder Promedio", f"{df_tipo['Total'].mean():.0f}")
        col3.metric("Más Fuerte", top_tipo.iloc[0]['Nombre'] if len(top_tipo) > 0 else "N/A")
        col4.metric("Poder Máximo", f"{top_tipo.iloc[0]['Total']}" if len(top_tipo) > 0 else "N/A")
        
        # Gráfico
        fig_tipo = px.bar(
            top_tipo,
            x='Total',
            y='Nombre',
            orientation='h',
            title=f"Top {n_top} Pokémon de tipo {tipo_seleccionado}",
            color='Total',
            color_continuous_scale='viridis',
            hover_data=['País', 'Ataque', 'Defensa', 'Velocidad']
        )
        st.plotly_chart(fig_tipo, config={'displayModeBar': False}, use_container_width=True)
        
        # Comparación con otros tipos
        st.subheader("📊 Comparación con Otros Tipos")
        comparacion_tipos = df_filtrado.groupby('Tipo')['Total'].agg(['mean', 'max', 'count']).reset_index()
        comparacion_tipos.columns = ['Tipo', 'Promedio', 'Máximo', 'Cantidad']
        comparacion_tipos = comparacion_tipos.sort_values('Promedio', ascending=False)
        
        # Destacar el tipo seleccionado
        comparacion_tipos['Color'] = comparacion_tipos['Tipo'].apply(lambda x: 'Seleccionado' if x == tipo_seleccionado else 'Otros')
        
        fig_comp = px.scatter(
            comparacion_tipos,
            x='Promedio',
            y='Máximo',
            size='Cantidad',
            color='Color',
            hover_name='Tipo',
            title="Comparación de Tipos (Promedio vs Máximo)",
            color_discrete_map={'Seleccionado': '#FF6B6B', 'Otros': '#4ECDC4'}
        )
        st.plotly_chart(fig_comp, config={'displayModeBar': False}, use_container_width=True)
        
        st.dataframe(top_tipo[['Nombre', 'País', 'HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad', 'Total']], width='stretch')
    
    elif tipo_ranking == "Por País":
        st.subheader("🌍 Rankings por País")
        
        pais_seleccionado = st.selectbox("Selecciona un país:", sorted(df_filtrado['País'].unique()), key="select_pais_ranking")
        df_pais = df_filtrado[df_filtrado['País'] == pais_seleccionado]
        
        n_top = st.slider("Top N:", 5, 20, 10, key="slider_por_pais")
        top_pais = df_pais.nlargest(n_top, 'Total')
        
        # Métricas del país
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Pokémon", len(df_pais))
        col2.metric("Poder Promedio", f"{df_pais['Total'].mean():.0f}")
        col3.metric("Tipo más Común", df_pais['Tipo'].mode()[0] if len(df_pais) > 0 else "N/A")
        col4.metric("Más Fuerte", top_pais.iloc[0]['Nombre'] if len(top_pais) > 0 else "N/A")
        
        # Gráfico principal
        fig_pais = px.bar(
            top_pais,
            x='Total',
            y='Nombre',
            color='Tipo',
            orientation='h',
            title=f"Top {n_top} Pokémon de {pais_seleccionado}",
            hover_data=['Ataque', 'Defensa', 'Velocidad']
        )
        st.plotly_chart(fig_pais, config={'displayModeBar': False}, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Distribución por tipo
            tipo_dist = df_pais['Tipo'].value_counts().reset_index()
            tipo_dist.columns = ['Tipo', 'Cantidad']
            fig_tipos_pais = px.pie(
                tipo_dist,
                values='Cantidad',
                names='Tipo',
                title=f"Distribución de Tipos en {pais_seleccionado}",
                hole=0.4
            )
            st.plotly_chart(fig_tipos_pais, config={'displayModeBar': False}, use_container_width=True)
        
        with col2:
            # Estadísticas promedio
            stats_cols = ['HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad']
            promedios = df_pais[stats_cols].mean()
            
            fig_stats_pais = go.Figure()
            fig_stats_pais.add_trace(go.Scatterpolar(
                r=promedios.values,
                theta=stats_cols,
                fill='toself',
                name=pais_seleccionado
            ))
            fig_stats_pais.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 150])),
                title=f"Perfil Promedio de {pais_seleccionado}"
            )
            st.plotly_chart(fig_stats_pais, config={'displayModeBar': False}, use_container_width=True)
        
        st.dataframe(top_pais[['Nombre', 'Tipo', 'HP', 'Ataque', 'Defensa', 'Sp. Atk', 'Sp. Def', 'Velocidad', 'Total']], width='stretch')
        
        # Comparación con otros países
        st.subheader("🌎 Comparación con Otros Países")
        comparacion_paises = df_filtrado.groupby('País').agg({
            'Total': ['mean', 'max'],
            'Nombre': 'count'
        }).reset_index()
        comparacion_paises.columns = ['País', 'Promedio', 'Máximo', 'Cantidad']
        comparacion_paises = comparacion_paises.sort_values('Promedio', ascending=False).head(20)
        
        comparacion_paises['Color'] = comparacion_paises['País'].apply(lambda x: 'Seleccionado' if x == pais_seleccionado else 'Otros')
        
        fig_comp_paises = px.bar(
            comparacion_paises,
            x='Promedio',
            y='País',
            color='Color',
            orientation='h',
            title="Top 20 Países por Poder Promedio",
            color_discrete_map={'Seleccionado': '#FF6B6B', 'Otros': '#4ECDC4'},
            hover_data=['Máximo', 'Cantidad']
        )
        st.plotly_chart(fig_comp_paises, config={'displayModeBar': False}, use_container_width=True)

# ================================================================
# --- CONCLUSIÓN ---
# ================================================================
st.markdown("---")
st.markdown("""
💡 **Conclusión:**  
Este dashboard avanzado te permite explorar en profundidad el mundo Pokémon desde múltiples perspectivas:
- 📊 **Análisis estadístico** completo de todas las variables
- 🌍 **Distribución geográfica** y patrones regionales  
- ⚔️ **Comparaciones de combate** y arquetipos estratégicos
- 🏆 **Rankings personalizados** según tus criterios

¡Explora, compara y descubre quién sería tu Pokémon ideal para cualquier situación! ⚡
""")

# Footer con información adicional
st.sidebar.markdown("---")
st.sidebar.info(f"""
📈 **Datos actuales:**
- Total de Pokémon: {len(df_filtrado)}
- Filtrados: {len(df_filtrado)}/{len(df)}
- Tipos únicos: {df_filtrado['Tipo'].nunique()}
- Países: {df_filtrado['País'].nunique()}
""")