import streamlit as st
import pandas as pd
from datetime import date, timedelta
import random

# ──────────────────────────────────────────────
#  CONFIGURACIÓN DE LA PÁGINA
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="LicitAR – Licitaciones Públicas Argentina",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────
#  CSS PERSONALIZADO
# ──────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;600;700&family=IBM+Plex+Mono:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'IBM Plex Sans', sans-serif;
}

/* Fondo general */
.stApp {
    background-color: #0d1117;
    color: #e6edf3;
}

/* Header principal */
.main-header {
    background: linear-gradient(135deg, #1a3a5c 0%, #0d2137 60%, #091520 100%);
    border: 1px solid #30475e;
    border-radius: 12px;
    padding: 28px 36px;
    margin-bottom: 24px;
    box-shadow: 0 4px 32px rgba(0,120,255,0.10);
}
.main-header h1 {
    font-size: 2.2rem;
    font-weight: 700;
    color: #58a6ff;
    margin: 0 0 6px 0;
    letter-spacing: -0.5px;
}
.main-header p {
    color: #8b949e;
    font-size: 1rem;
    margin: 0;
}

/* Tarjetas de métricas */
.metric-card {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 10px;
    padding: 18px 22px;
    text-align: center;
    transition: border-color 0.2s;
}
.metric-card:hover { border-color: #58a6ff; }
.metric-number {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 2rem;
    font-weight: 600;
    color: #58a6ff;
}
.metric-label {
    font-size: 0.8rem;
    color: #8b949e;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 4px;
}

/* Tabla */
.dataframe {
    border-radius: 10px !important;
    overflow: hidden !important;
    font-size: 0.87rem !important;
}

/* Badges de estado */
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.5px;
}
.badge-abierta   { background: #0d4429; color: #3fb950; border: 1px solid #238636; }
.badge-proxima   { background: #2d2a00; color: #e3b341; border: 1px solid #9e6a03; }
.badge-cerrada   { background: #2d1a1a; color: #f85149; border: 1px solid #8b1a1a; }

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #161b22 !important;
    border-right: 1px solid #30363d;
}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stMultiSelect label,
section[data-testid="stSidebar"] .stTextInput label {
    color: #8b949e !important;
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Checklist */
.checklist-box {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 10px;
    padding: 20px;
    margin-top: 8px;
}
.checklist-item {
    display: flex;
    align-items: center;
    padding: 8px 0;
    border-bottom: 1px solid #21262d;
    font-size: 0.9rem;
}
.checklist-item:last-child { border-bottom: none; }
.check-ok   { color: #3fb950; margin-right: 10px; font-size: 1.1rem; }
.check-warn { color: #e3b341; margin-right: 10px; font-size: 1.1rem; }
.check-no   { color: #8b949e; margin-right: 10px; font-size: 1.1rem; }

/* Botones */
.stButton>button {
    background: #1f6feb;
    color: white;
    border: none;
    border-radius: 6px;
    font-weight: 600;
    padding: 8px 20px;
    transition: background 0.2s;
}
.stButton>button:hover { background: #388bfd; }

/* Sección de info de scraping */
.info-box {
    background: #1a2233;
    border: 1px solid #30475e;
    border-left: 4px solid #58a6ff;
    border-radius: 0 10px 10px 0;
    padding: 16px 20px;
    margin: 12px 0;
    font-size: 0.9rem;
    color: #c9d1d9;
}

.step-box {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 10px;
    padding: 16px 20px;
    margin: 8px 0;
}
.step-number {
    font-family: 'IBM Plex Mono', monospace;
    color: #58a6ff;
    font-weight: 700;
    font-size: 1.1rem;
}
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  DATOS DE EJEMPLO (tu "base de datos" inicial)
# ──────────────────────────────────────────────
@st.cache_data
def cargar_datos():
    hoy = date.today()
    datos = [
        {
            "ID": "LIC-001",
            "Organismo": "COMPR.AR – Min. Economía Nación",
            "Nombre de la Licitación": "Adquisición de equipamiento informático para organismos nacionales",
            "Rubro": "Tecnología / Informática",
            "Monto estimado": "$85.000.000",
            "Fecha apertura": (hoy + timedelta(days=12)).strftime("%d/%m/%Y"),
            "Estado": "Abierta",
            "Jurisdicción": "Nacional",
            "Fuente": "https://www.argentina.gob.ar/comprargob",
            "Pliego": "https://www.argentina.gob.ar/comprargob/pliego/001",
            "Visita técnica requerida": True,
            "Garantía de oferta": True,
            "Inscripción SIPRO": True,
            "Trámites previos": "SIPRO, Certificado Fiscal AFIP",
            "Trámites posteriores": "Garantía de adjudicación 10%",
            "Notas": "Requiere habilitación ONTI",
        },
        {
            "ID": "LIC-002",
            "Organismo": "Gob. Buenos Aires – CONTRAT.AR",
            "Nombre de la Licitación": "Mantenimiento y reparación de edificios públicos – Zona Sur",
            "Rubro": "Construcción / Mantenimiento",
            "Monto estimado": "$210.000.000",
            "Fecha apertura": (hoy + timedelta(days=5)).strftime("%d/%m/%Y"),
            "Estado": "Próxima",
            "Jurisdicción": "Provincia Bs. As.",
            "Fuente": "https://contratar.gba.gob.ar",
            "Pliego": "https://contratar.gba.gob.ar/pliego/002",
            "Visita técnica requerida": True,
            "Garantía de oferta": True,
            "Inscripción SIPRO": False,
            "Trámites previos": "Registro Proveedores PBA, Acreditar experiencia",
            "Trámites posteriores": "Póliza de caución, Acta inicio de obra",
            "Notas": "Visita obligatoria el 3er día hábil",
        },
        {
            "ID": "LIC-003",
            "Organismo": "PAMI – Instituto INSSJP",
            "Nombre de la Licitación": "Servicio de limpieza integral de unidades de atención primaria",
            "Rubro": "Servicios / Limpieza",
            "Monto estimado": "$48.000.000",
            "Fecha apertura": (hoy + timedelta(days=20)).strftime("%d/%m/%Y"),
            "Estado": "Abierta",
            "Jurisdicción": "Nacional",
            "Fuente": "https://licitaciones.pami.org.ar",
            "Pliego": "https://licitaciones.pami.org.ar/pliego/003",
            "Visita técnica requerida": False,
            "Garantía de oferta": True,
            "Inscripción SIPRO": True,
            "Trámites previos": "SIPRO, Seguro de caución",
            "Trámites posteriores": "Acta de inicio, Seguro responsabilidad civil",
            "Notas": "Sin visita previa requerida",
        },
        {
            "ID": "LIC-004",
            "Organismo": "GCBA – Ministerio de Salud CABA",
            "Nombre de la Licitación": "Provisión de insumos médicos descartables para hospitales",
            "Rubro": "Salud / Insumos médicos",
            "Monto estimado": "$320.000.000",
            "Fecha apertura": (hoy + timedelta(days=30)).strftime("%d/%m/%Y"),
            "Estado": "Abierta",
            "Jurisdicción": "CABA",
            "Fuente": "https://buenosaires.gob.ar/hacienda/compras",
            "Pliego": "https://buenosaires.gob.ar/pliego/004",
            "Visita técnica requerida": False,
            "Garantía de oferta": True,
            "Inscripción SIPRO": False,
            "Trámites previos": "Registro GCBA, HABILITACIÓN ANMAT",
            "Trámites posteriores": "Factura electrónica CAE, Remito firmado",
            "Notas": "Requiere ANMAT para productos médicos",
        },
        {
            "ID": "LIC-005",
            "Organismo": "YPF S.A. – Compras Corporativas",
            "Nombre de la Licitación": "Transporte de personal a plantas industriales – Región Patagonia",
            "Rubro": "Transporte / Logística",
            "Monto estimado": "$95.000.000",
            "Fecha apertura": (hoy + timedelta(days=8)).strftime("%d/%m/%Y"),
            "Estado": "Próxima",
            "Jurisdicción": "Nacional (YPF)",
            "Fuente": "https://compras.ypf.com",
            "Pliego": "https://compras.ypf.com/pliego/005",
            "Visita técnica requerida": True,
            "Garantía de oferta": True,
            "Inscripción SIPRO": False,
            "Trámites previos": "Alta en portal YPF, Seguro específico, Licencias habilitantes",
            "Trámites posteriores": "Informe mensual de servicio, Factura A",
            "Notas": "Requiere vehículos de hasta 5 años de antigüedad",
        },
        {
            "ID": "LIC-006",
            "Organismo": "Gob. Córdoba – Compras y Contrataciones",
            "Nombre de la Licitación": "Adquisición de mobiliario escolar – Ciclo lectivo 2026",
            "Rubro": "Educación / Mobiliario",
            "Monto estimado": "$67.000.000",
            "Fecha apertura": (hoy - timedelta(days=3)).strftime("%d/%m/%Y"),
            "Estado": "Cerrada",
            "Jurisdicción": "Provincia Córdoba",
            "Fuente": "https://compras.cba.gov.ar",
            "Pliego": "https://compras.cba.gov.ar/pliego/006",
            "Visita técnica requerida": False,
            "Garantía de oferta": True,
            "Inscripción SIPRO": False,
            "Trámites previos": "Registro proveedores Córdoba",
            "Trámites posteriores": "Acta recepción definitiva",
            "Notas": "Ya cerrada – solo referencia",
        },
        {
            "ID": "LIC-007",
            "Organismo": "Gob. Mendoza – Obras Públicas",
            "Nombre de la Licitación": "Construcción de red de agua potable – Lavalle Norte",
            "Rubro": "Obras Públicas / Infraestructura",
            "Monto estimado": "$580.000.000",
            "Fecha apertura": (hoy + timedelta(days=45)).strftime("%d/%m/%Y"),
            "Estado": "Abierta",
            "Jurisdicción": "Provincia Mendoza",
            "Fuente": "https://licitaciones.mendoza.gov.ar",
            "Pliego": "https://licitaciones.mendoza.gov.ar/pliego/007",
            "Visita técnica requerida": True,
            "Garantía de oferta": True,
            "Inscripción SIPRO": False,
            "Trámites previos": "Registro IREY Mendoza, Capacidad técnica, Fondo de reparo",
            "Trámites posteriores": "Seguro todo riesgo construcción, Libro de obra",
            "Notas": "Visita de obra OBLIGATORIA con certificación",
        },
    ]
    return pd.DataFrame(datos)

df = cargar_datos()

# ──────────────────────────────────────────────
#  ENCABEZADO
# ──────────────────────────────────────────────
st.markdown("""
<div class="main-header">
  <h1>🏛️ LicitAR</h1>
  <p>Central de Licitaciones Públicas · Argentina · Nacional y Provincial</p>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  MÉTRICAS RESUMEN
# ──────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""<div class="metric-card">
        <div class="metric-number">{len(df)}</div>
        <div class="metric-label">Total Licitaciones</div>
    </div>""", unsafe_allow_html=True)
with col2:
    abiertas = len(df[df["Estado"] == "Abierta"])
    st.markdown(f"""<div class="metric-card">
        <div class="metric-number" style="color:#3fb950">{abiertas}</div>
        <div class="metric-label">Abiertas</div>
    </div>""", unsafe_allow_html=True)
with col3:
    proximas = len(df[df["Estado"] == "Próxima"])
    st.markdown(f"""<div class="metric-card">
        <div class="metric-number" style="color:#e3b341">{proximas}</div>
        <div class="metric-label">Por vencer (&lt;10 días)</div>
    </div>""", unsafe_allow_html=True)
with col4:
    jurisdicciones = df["Jurisdicción"].nunique()
    st.markdown(f"""<div class="metric-card">
        <div class="metric-number">{jurisdicciones}</div>
        <div class="metric-label">Jurisdicciones</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ──────────────────────────────────────────────
#  TABS PRINCIPALES
# ──────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Tabla de Licitaciones",
    "✅ Checklist de Requisitos",
    "🔍 Cómo obtener más datos",
    "📖 Guía de inicio rápido"
])

# ══════════════════════════════════════════════
#  TAB 1: TABLA PRINCIPAL
# ══════════════════════════════════════════════
with tab1:
    # ── Filtros en sidebar ──
    with st.sidebar:
        st.markdown("## 🔎 Filtros")

        texto_busqueda = st.text_input(
            "Buscar por nombre o rubro",
            placeholder="ej: limpieza, informática..."
        )

        estados = st.multiselect(
            "Estado",
            options=["Abierta", "Próxima", "Cerrada"],
            default=["Abierta", "Próxima"]
        )

        jurisdicciones_opts = sorted(df["Jurisdicción"].unique().tolist())
        jurisdiccion = st.multiselect(
            "Jurisdicción",
            options=jurisdicciones_opts,
            default=jurisdicciones_opts
        )

        rubros_opts = sorted(df["Rubro"].unique().tolist())
        rubros = st.multiselect(
            "Rubro",
            options=rubros_opts,
            default=rubros_opts
        )

        visita = st.checkbox("Solo con visita técnica requerida", value=False)
        sipro = st.checkbox("Solo con inscripción SIPRO requerida", value=False)

        st.markdown("---")
        st.markdown("**📅 Próximas aperturas**")
        dias = st.slider("Aperturas en los próximos N días", 1, 60, 30)

    # ── Aplicar filtros ──
    df_filtrado = df.copy()

    if texto_busqueda:
        mask = (
            df_filtrado["Nombre de la Licitación"].str.contains(texto_busqueda, case=False, na=False) |
            df_filtrado["Rubro"].str.contains(texto_busqueda, case=False, na=False) |
            df_filtrado["Organismo"].str.contains(texto_busqueda, case=False, na=False)
        )
        df_filtrado = df_filtrado[mask]

    if estados:
        df_filtrado = df_filtrado[df_filtrado["Estado"].isin(estados)]

    if jurisdiccion:
        df_filtrado = df_filtrado[df_filtrado["Jurisdicción"].isin(jurisdiccion)]

    if rubros:
        df_filtrado = df_filtrado[df_filtrado["Rubro"].isin(rubros)]

    if visita:
        df_filtrado = df_filtrado[df_filtrado["Visita técnica requerida"] == True]

    if sipro:
        df_filtrado = df_filtrado[df_filtrado["Inscripción SIPRO"] == True]

    st.markdown(f"**{len(df_filtrado)} licitaciones encontradas**")

    # ── Tabla con columnas clave ──
    columnas_tabla = [
        "ID", "Organismo", "Nombre de la Licitación",
        "Rubro", "Monto estimado", "Fecha apertura",
        "Estado", "Jurisdicción"
    ]
    df_mostrar = df_filtrado[columnas_tabla].copy()

    st.dataframe(
        df_mostrar,
        use_container_width=True,
        hide_index=True,
        column_config={
            "ID": st.column_config.TextColumn("ID", width="small"),
            "Estado": st.column_config.TextColumn("Estado", width="small"),
            "Monto estimado": st.column_config.TextColumn("Monto", width="medium"),
            "Fecha apertura": st.column_config.TextColumn("Apertura", width="small"),
        }
    )

    # ── Detalle expandible ──
    st.markdown("---")
    st.markdown("### 🔗 Ver detalle y links de una licitación")
    id_seleccionado = st.selectbox(
        "Seleccioná el ID de la licitación",
        options=df_filtrado["ID"].tolist()
    )

    if id_seleccionado:
        fila = df[df["ID"] == id_seleccionado].iloc[0]
        col_a, col_b = st.columns([2, 1])

        with col_a:
            st.markdown(f"#### {fila['Nombre de la Licitación']}")
            st.markdown(f"**Organismo:** {fila['Organismo']}")
            st.markdown(f"**Rubro:** {fila['Rubro']}")
            st.markdown(f"**Monto estimado:** {fila['Monto estimado']}")
            st.markdown(f"**Fecha de apertura:** {fila['Fecha apertura']}")
            st.markdown(f"**Trámites previos:** {fila['Trámites previos']}")
            st.markdown(f"**Trámites posteriores:** {fila['Trámites posteriores']}")
            if fila['Notas']:
                st.info(f"📝 {fila['Notas']}")

        with col_b:
            st.markdown("#### 🔗 Accesos directos")
            st.link_button("🌐 Ir a la fuente oficial", fila["Fuente"])
            st.link_button("📄 Descargar pliego", fila["Pliego"])

    # ── Exportar ──
    st.markdown("---")
    csv = df_filtrado[columnas_tabla].to_csv(index=False, encoding="utf-8-sig")
    st.download_button(
        "⬇️ Exportar tabla a Excel/CSV",
        data=csv,
        file_name="licitaciones_ar.csv",
        mime="text/csv"
    )

# ══════════════════════════════════════════════
#  TAB 2: CHECKLIST
# ══════════════════════════════════════════════
with tab2:
    st.markdown("### ✅ Checklist de requisitos por licitación")
    st.markdown("Seleccioná una licitación y revisá qué necesitás tener listo antes de presentar.")

    id_check = st.selectbox(
        "Elegí la licitación a revisar",
        options=df["ID"].tolist(),
        format_func=lambda x: f"{x} – {df[df['ID']==x]['Nombre de la Licitación'].values[0][:55]}..."
    )

    fila = df[df["ID"] == id_check].iloc[0]

    st.markdown(f"#### {fila['Nombre de la Licitación']}")
    st.markdown(f"*{fila['Organismo']}* · Apertura: **{fila['Fecha apertura']}**")

    col_check1, col_check2 = st.columns(2)

    with col_check1:
        st.markdown("##### 📋 Requisitos previos")

        items_previos = [
            ("Fecha de apertura registrada en calendario", True),
            ("Pliego descargado y leído completo", None),
            ("Inscripción SIPRO vigente", fila["Inscripción SIPRO"]),
            ("Visita técnica agendada", fila["Visita técnica requerida"]),
            ("Trámites previos iniciados", None),
            ("Garantía de oferta preparada", fila["Garantía de oferta"]),
        ]

        for nombre, requerido in items_previos:
            if requerido is True:
                icono = "✅"
                css = "check-ok"
                txt = "Requerido"
            elif requerido is False:
                icono = "➖"
                css = "check-no"
                txt = "No requerido"
            else:
                icono = "⚠️"
                css = "check-warn"
                txt = "Verificar en pliego"

            st.markdown(f"""
            <div class="checklist-item">
                <span class="{css}">{icono}</span>
                <span><b>{nombre}</b><br>
                <small style="color:#8b949e">{txt}</small></span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="info-box" style="margin-top:12px">
        <b>Trámites previos específicos:</b><br>
        {fila['Trámites previos']}
        </div>
        """, unsafe_allow_html=True)

    with col_check2:
        st.markdown("##### 📦 Requisitos posteriores a la adjudicación")

        items_post = [
            ("Notificación de adjudicación recibida", None),
            ("Garantía de adjudicación presentada", fila["Garantía de oferta"]),
            ("Contrato firmado", None),
            ("Inicio de actividad / obra", None),
            ("Informes de avance programados", None),
            ("Facturación electrónica configurada", None),
        ]

        for nombre, requerido in items_post:
            if requerido is True:
                icono = "✅"
                css = "check-ok"
                txt = "Requerido"
            elif requerido is False:
                icono = "➖"
                css = "check-no"
                txt = "No requerido"
            else:
                icono = "⚠️"
                css = "check-warn"
                txt = "Verificar en pliego"

            st.markdown(f"""
            <div class="checklist-item">
                <span class="{css}">{icono}</span>
                <span><b>{nombre}</b><br>
                <small style="color:#8b949e">{txt}</small></span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="info-box" style="margin-top:12px">
        <b>Trámites posteriores específicos:</b><br>
        {fila['Trámites posteriores']}
        </div>
        """, unsafe_allow_html=True)

    # Progreso visual
    st.markdown("---")
    st.markdown("##### 📊 Mi progreso en esta licitación")
    col_p1, col_p2, col_p3, col_p4 = st.columns(4)
    with col_p1:
        st.checkbox("Pliego descargado")
    with col_p2:
        st.checkbox("Visita técnica realizada")
    with col_p3:
        st.checkbox("SIPRO al día")
    with col_p4:
        st.checkbox("Garantía lista")

# ══════════════════════════════════════════════
#  TAB 3: CÓMO OBTENER DATOS (SCRAPING)
# ══════════════════════════════════════════════
with tab3:
    st.markdown("### 🔍 ¿Cómo traer datos automáticamente de sitios del gobierno?")

    st.markdown("""
    <div class="info-box">
    <b>¿Qué es el Web Scraping?</b><br>
    Es como tener un "robot" que entra a una página web, lee la información y la copia 
    automáticamente a tu base de datos. No necesitás hacerlo a mano.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 🛠️ Herramientas visuales (sin programar)")

    herramientas = [
        {
            "nombre": "🟢 Apify.com",
            "nivel": "Muy fácil",
            "precio": "Gratis hasta 5$/mes",
            "descripcion": "Plataforma visual con 'scrapers' listos para páginas de gobierno. Tiene plantillas específicas para Argentina.",
            "url": "https://apify.com"
        },
        {
            "nombre": "🔵 Octoparse",
            "nivel": "Fácil",
            "precio": "Plan gratis disponible",
            "descripcion": "Interfaz drag & drop. Apuntás y clic en los elementos que querés capturar. Sin código.",
            "url": "https://octoparse.com"
        },
        {
            "nombre": "🟡 Browse.ai",
            "nivel": "Muy fácil",
            "precio": "Gratis 50 corridas/mes",
            "descripcion": "Grabás lo que hace el robot en el navegador. Automatiza extracción de tablas completas.",
            "url": "https://browse.ai"
        },
        {
            "nombre": "🟠 PhantomBuster",
            "nivel": "Fácil",
            "precio": "14 días gratis",
            "descripcion": "Especializado en extraer datos estructurados. Exporta directo a Google Sheets.",
            "url": "https://phantombuster.com"
        },
    ]

    for h in herramientas:
        st.markdown(f"""
        <div class="step-box">
        <b>{h['nombre']}</b> &nbsp;|&nbsp; 
        <span style="color:#3fb950">{h['nivel']}</span> &nbsp;|&nbsp;
        <span style="color:#e3b341">{h['precio']}</span><br>
        <span style="color:#8b949e; font-size:0.9rem">{h['descripcion']}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("#### 📡 APIs oficiales disponibles (datos sin scraping)")
    st.markdown("""
    <div class="info-box">
    Algunos portales del gobierno ya tienen una <b>API pública</b> (una puerta de acceso 
    automática a sus datos). Es más confiable que el scraping:
    <ul style="margin-top:8px; color:#c9d1d9">
    <li><b>datos.gob.ar</b> – Portal oficial de datos abiertos de Nación</li>
    <li><b>COMPR.AR</b> – Tiene sección de datos descargables en CSV</li>
    <li><b>BAC (GCBA)</b> – Buenos Aires Compras tiene exportación directa</li>
    <li><b>data.buenosaires.gob.ar</b> – Datos abiertos CABA</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### ⚙️ Flujo recomendado para automatizar")
    pasos_auto = [
        ("1", "Configurar Browse.ai o Octoparse para cada fuente (COMPR.AR, PAMI, YPF, etc.)"),
        ("2", "El robot corre automáticamente cada noche o cada semana"),
        ("3", "Los datos se guardan en Google Sheets (gratuito)"),
        ("4", "Esta app Streamlit lee el Google Sheets y muestra la tabla"),
        ("5", "Vos solo revisás la tabla cada mañana desde tu celular"),
    ]
    for num, paso in pasos_auto:
        st.markdown(f"""
        <div class="step-box">
        <span class="step-number">Paso {num}</span><br>
        <span style="color:#c9d1d9; font-size:0.9rem">{paso}</span>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════
#  TAB 4: GUÍA DE INICIO
# ══════════════════════════════════════════════
with tab4:
    st.markdown("### 📖 Cómo publicar esta página HOY MISMO – Paso a Paso")

    st.markdown("""
    <div class="info-box">
    Vamos a usar <b>Streamlit Community Cloud</b> que es 100% gratuito. 
    En 20 minutos tenés la página funcionando en internet, accesible desde cualquier dispositivo.
    </div>
    """, unsafe_allow_html=True)

    pasos = [
        {
            "num": "01",
            "titulo": "Crear cuenta en GitHub (gratis)",
            "detalle": "Entrá a github.com y creá una cuenta gratuita. GitHub es donde va a vivir el código de tu app.",
            "link": "https://github.com/signup"
        },
        {
            "num": "02",
            "titulo": "Crear repositorio nuevo",
            "detalle": "En GitHub, hacé clic en 'New repository'. Llamalo 'licitar-ar'. Dejá todo por defecto y hacé clic en 'Create repository'.",
            "link": None
        },
        {
            "num": "03",
            "titulo": "Subir los archivos",
            "detalle": "Descargá el archivo licitaciones_app.py que te generé. En GitHub, hacé clic en 'Add file' → 'Upload files'. Subí ese archivo.",
            "link": None
        },
        {
            "num": "04",
            "titulo": "Crear el archivo requirements.txt",
            "detalle": "En GitHub, hacé clic en 'Add file' → 'Create new file'. Llamalo requirements.txt y pegá esto adentro:\nstreamlit\npandas\nopenpyxl",
            "link": None
        },
        {
            "num": "05",
            "titulo": "Crear cuenta en Streamlit Cloud (gratis)",
            "detalle": "Entrá a share.streamlit.io y creá una cuenta usando tu cuenta de GitHub (es automático).",
            "link": "https://share.streamlit.io"
        },
        {
            "num": "06",
            "titulo": "Publicar la app",
            "detalle": "En Streamlit Cloud, hacé clic en 'New app'. Seleccioná tu repositorio 'licitar-ar'. En 'Main file path' poné: licitaciones_app.py. Hacé clic en 'Deploy!'",
            "link": None
        },
        {
            "num": "07",
            "titulo": "¡Listo! Compartí el link",
            "detalle": "En 2-3 minutos va a aparecer un link como: https://tu-usuario-licitar-ar.streamlit.app — Ese es el link de tu página, podés compartirlo con quien quieras.",
            "link": None
        },
    ]

    for paso in pasos:
        link_html = f'<br><a href="{paso["link"]}" style="color:#58a6ff; font-size:0.85rem" target="_blank">→ Ir al sitio</a>' if paso["link"] else ""
        st.markdown(f"""
        <div class="step-box">
        <span class="step-number">Paso {paso['num']}</span> &nbsp; 
        <b style="color:#e6edf3">{paso['titulo']}</b>
        <br><span style="color:#8b949e; font-size:0.9rem">{paso['detalle']}</span>
        {link_html}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("#### 💡 Herramientas alternativas si Streamlit te parece complejo")

    alternativas = [
        ("Glide", "glideapps.com", "Apps desde Google Sheets con cero código. Muy visual.", "Muy fácil", "Gratis / $25/mes"),
        ("Softr", "softr.io", "Páginas web conectadas a Airtable o Google Sheets. Sin código.", "Muy fácil", "Gratis / $49/mes"),
        ("Retool", "retool.com", "Dashboard interno con drag & drop. Ideal para equipos.", "Fácil", "$10/mes"),
        ("Bubble", "bubble.io", "El más potente sin código. Curva de aprendizaje media.", "Media", "Gratis / $25/mes"),
    ]

    cols = st.columns(4)
    for i, (nombre, url, desc, nivel, precio) in enumerate(alternativas):
        with cols[i]:
            st.markdown(f"""
            <div class="metric-card" style="text-align:left; padding:16px">
            <b style="color:#58a6ff">{nombre}</b><br>
            <span style="color:#8b949e; font-size:0.78rem">{desc}</span><br>
            <span style="color:#3fb950; font-size:0.75rem">✓ {nivel}</span><br>
            <span style="color:#e3b341; font-size:0.75rem">💲 {precio}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("#### 📊 Estructura recomendada para tu base de datos / Excel")

    ejemplo_excel = pd.DataFrame({
        "ID": ["LIC-001", "LIC-002"],
        "Organismo": ["COMPR.AR", "PAMI"],
        "Nombre": ["Equipamiento informático...", "Servicio de limpieza..."],
        "Rubro": ["Tecnología", "Servicios"],
        "Monto_estimado": [85000000, 48000000],
        "Fecha_apertura": ["2026-05-03", "2026-05-11"],
        "Estado": ["Abierta", "Abierta"],
        "Jurisdiccion": ["Nacional", "Nacional"],
        "URL_fuente": ["https://comprargob.ar/...", "https://pami.org.ar/..."],
        "URL_pliego": ["https://comprargob.ar/p1", "https://pami.org.ar/p2"],
        "Visita_tecnica": [True, False],
        "Garantia_oferta": [True, True],
        "SIPRO": [True, True],
        "Tramites_previos": ["SIPRO, AFIP", "SIPRO"],
        "Tramites_post": ["Garantía 10%", "Póliza seguro"],
        "Notas": ["Requiere ONTI", "Sin visita"],
    })

    st.dataframe(ejemplo_excel, use_container_width=True, hide_index=True)
    csv_ejemplo = ejemplo_excel.to_csv(index=False, encoding="utf-8-sig")
    st.download_button(
        "⬇️ Descargar plantilla Excel de ejemplo",
        data=csv_ejemplo,
        file_name="plantilla_licitaciones.csv",
        mime="text/csv"
    )

# ── Footer ──
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#484f58; font-size:0.8rem; padding:12px">
LicitAR · Prototipo · Datos de ejemplo — 
Reemplazá los datos con info real de COMPR.AR, CONTRAT.AR, PAMI y portales provinciales.
</div>
""", unsafe_allow_html=True)
