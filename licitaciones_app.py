import streamlit as st
import pandas as pd
from datetime import date, timedelta

# ─────────────────────────────────────────────────────────────────────────────
#  CONFIGURACIÓN
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LicitAR – Portal de Licitaciones",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
#  CSS GLOBAL — diseño tipo Growin/portal SaaS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,300;0,400;0,500;0,600;0,700&display=swap');

/* ── Reset y base ── */
html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
    background-color: #f5f6fa !important;
    color: #1a1a2e !important;
}
.block-container { padding: 0 !important; max-width: 100% !important; }
header[data-testid="stHeader"] { display: none !important; }
.stDeployButton { display: none !important; }
#MainMenu { visibility: hidden !important; }
footer { display: none !important; }
section[data-testid="stSidebar"] { display: none !important; }

/* ── TOPBAR ── */
.topbar {
    position: sticky; top: 0; z-index: 999;
    background: #ffffff;
    border-bottom: 1px solid #e8eaf0;
    padding: 0 28px;
    height: 56px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.topbar-logo {
    display: flex; align-items: center; gap: 10px;
    font-size: 1.15rem; font-weight: 700; color: #1a1a2e;
    text-decoration: none;
}
.logo-box {
    width: 32px; height: 32px; border-radius: 8px;
    background: #1a56db;
    display: flex; align-items: center; justify-content: center;
    color: #fff; font-size: 0.85rem; font-weight: 700;
}
.topbar-nav { display: flex; gap: 2px; }
.nav-btn {
    padding: 6px 14px; border-radius: 8px;
    font-size: 0.82rem; font-weight: 500;
    color: #6b7280; cursor: pointer;
    border: none; background: none;
    transition: all 0.15s;
}
.nav-btn:hover { background: #f3f4f8; color: #1a1a2e; }
.nav-btn.active { background: #eff4ff; color: #1a56db; font-weight: 600; }
.topbar-right { display: flex; align-items: center; gap: 10px; }
.update-badge {
    font-size: 0.72rem; color: #6b7280;
    background: #f3f4f8; border-radius: 6px;
    padding: 4px 9px; border: 1px solid #e8eaf0;
}
.avatar {
    width: 34px; height: 34px; border-radius: 50%;
    background: #1a56db; color: #fff;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.75rem; font-weight: 700; cursor: pointer;
}

/* ── LAYOUT PRINCIPAL ── */
.portal-layout {
    display: flex;
    min-height: calc(100vh - 56px);
}

/* ── SIDEBAR IZQUIERDO ── */
.left-sidebar {
    width: 220px; min-width: 220px;
    background: #ffffff;
    border-right: 1px solid #e8eaf0;
    padding: 20px 12px;
    position: sticky; top: 56px;
    height: calc(100vh - 56px);
    overflow-y: auto;
}
.sidebar-section { margin-bottom: 24px; }
.sidebar-section-label {
    font-size: 0.67rem; font-weight: 600;
    color: #9ca3af; text-transform: uppercase;
    letter-spacing: 0.8px; padding: 0 10px;
    margin-bottom: 6px;
}
.sidebar-link {
    display: flex; align-items: center; gap: 9px;
    padding: 7px 10px; border-radius: 8px;
    font-size: 0.82rem; color: #4b5563;
    cursor: pointer; margin-bottom: 2px;
    transition: all 0.15s; text-decoration: none;
}
.sidebar-link:hover { background: #f3f4f8; color: #1a1a2e; }
.sidebar-link.active {
    background: #eff4ff; color: #1a56db; font-weight: 600;
}
.sidebar-badge {
    margin-left: auto; font-size: 0.65rem; font-weight: 600;
    padding: 1px 7px; border-radius: 10px;
}
.sb-green { background: #dcfce7; color: #166534; }
.sb-gray  { background: #f3f4f8; color: #6b7280; }
.sb-red   { background: #fee2e2; color: #991b1b; }
.sb-blue  { background: #dbeafe; color: #1e40af; }

/* ── CONTENIDO PRINCIPAL ── */
.main-area { flex: 1; padding: 24px 28px; min-width: 0; }

/* ── COUNTER HERO ── */
.counter-hero {
    background: linear-gradient(120deg, #1a56db 0%, #1e40af 100%);
    border-radius: 14px;
    padding: 28px 32px;
    margin-bottom: 24px;
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
}
.hero-left h2 {
    font-size: 1.25rem; font-weight: 700;
    margin-bottom: 4px; color: #fff;
}
.hero-left p {
    font-size: 0.85rem; color: rgba(255,255,255,0.75); margin: 0;
}
.hero-counters { display: flex; gap: 28px; flex-wrap: wrap; }
.hero-counter { text-align: center; }
.hero-counter-num {
    font-size: 1.8rem; font-weight: 700; color: #fff;
    line-height: 1;
}
.hero-counter-lbl {
    font-size: 0.68rem; color: rgba(255,255,255,0.7);
    text-transform: uppercase; letter-spacing: 0.6px; margin-top: 3px;
}

/* ── MARKET TABS ── */
.market-tabs { display: flex; gap: 6px; margin-bottom: 18px; }
.market-tab {
    padding: 6px 16px; border-radius: 20px;
    font-size: 0.8rem; font-weight: 500;
    border: 1px solid #e8eaf0;
    background: #fff; color: #6b7280; cursor: pointer;
    transition: all 0.15s;
}
.market-tab:hover { border-color: #1a56db; color: #1a56db; }
.market-tab.active {
    background: #1a56db; color: #fff;
    border-color: #1a56db; font-weight: 600;
}

/* ── FILTROS ── */
.filters-row {
    display: flex; gap: 10px; margin-bottom: 16px;
    align-items: center; flex-wrap: wrap;
}
.filter-chip {
    padding: 5px 14px; border-radius: 20px;
    font-size: 0.78rem; font-weight: 500;
    border: 1px solid #e8eaf0; background: #fff;
    color: #6b7280; cursor: pointer; transition: all 0.15s;
}
.filter-chip:hover { border-color: #1a56db; color: #1a56db; }
.filter-chip.active {
    background: #eff4ff; color: #1a56db;
    border-color: #bfdbfe; font-weight: 600;
}

/* ── RESULTS HEADER ── */
.results-header {
    display: flex; align-items: center;
    justify-content: space-between;
    margin-bottom: 12px;
}
.results-count {
    font-size: 0.85rem; font-weight: 600; color: #1a1a2e;
}
.results-sort { font-size: 0.78rem; color: #6b7280; }

/* ── LICITACION CARD ── */
.lic-card {
    background: #fff;
    border: 1px solid #e8eaf0;
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 10px;
    cursor: pointer;
    transition: all 0.15s;
    position: relative;
    overflow: hidden;
}
.lic-card:hover {
    border-color: #bfdbfe;
    box-shadow: 0 2px 12px rgba(26,86,219,0.08);
}
.lic-card-top {
    display: flex; justify-content: space-between;
    align-items: flex-start; gap: 12px; margin-bottom: 8px;
}
.lic-title {
    font-size: 0.88rem; font-weight: 600;
    color: #1a1a2e; line-height: 1.35;
}
.lic-org {
    font-size: 0.77rem; color: #6b7280; margin-top: 2px;
}
.lic-right { text-align: right; flex-shrink: 0; }
.lic-amount {
    font-size: 0.9rem; font-weight: 700; color: #1a1a2e;
}
.lic-days { font-size: 0.72rem; color: #6b7280; margin-top: 2px; }
.lic-tags { display: flex; gap: 5px; flex-wrap: wrap; margin-bottom: 10px; }
.tag {
    font-size: 0.7rem; font-weight: 600;
    padding: 2px 8px; border-radius: 10px;
}
.tag-green  { background: #dcfce7; color: #166534; }
.tag-amber  { background: #fef3c7; color: #92400e; }
.tag-red    { background: #fee2e2; color: #991b1b; }
.tag-blue   { background: #dbeafe; color: #1e40af; }
.tag-gray   { background: #f3f4f8; color: #4b5563; }
.tag-purple { background: #ede9fe; color: #5b21b6; }
.lic-footer {
    display: flex; align-items: center;
    justify-content: space-between; margin-top: 4px;
}
.lic-actions { display: flex; gap: 6px; }
.act-btn {
    font-size: 0.72rem; font-weight: 500;
    padding: 4px 10px; border-radius: 6px;
    border: 1px solid #e8eaf0; background: #fff;
    color: #4b5563; cursor: pointer; transition: all 0.12s;
}
.act-btn:hover { border-color: #1a56db; color: #1a56db; }
.act-btn.follow {
    background: #eff4ff; color: #1a56db;
    border-color: #bfdbfe; font-weight: 600;
}
.urgency-strip {
    position: absolute; bottom: 0; left: 0; right: 0;
    height: 3px;
}
.urg-red    { background: #ef4444; }
.urg-amber  { background: #f59e0b; }
.urg-green  { background: #22c55e; }
.urg-gray   { background: #d1d5db; }

/* ── DETALLE PANEL (modal-like) ── */
.detail-overlay {
    background: #fff;
    border: 1px solid #e8eaf0;
    border-radius: 14px;
    padding: 22px 24px;
    margin-bottom: 20px;
}
.detail-title {
    font-size: 1rem; font-weight: 700;
    color: #1a1a2e; margin-bottom: 4px; line-height: 1.35;
}
.detail-org { font-size: 0.8rem; color: #6b7280; margin-bottom: 14px; }
.detail-grid {
    display: grid; grid-template-columns: 1fr 1fr;
    gap: 10px; margin-bottom: 16px;
}
.detail-kv {
    background: #f8f9fb;
    border-radius: 8px; padding: 10px 12px;
}
.detail-kv-label {
    font-size: 0.68rem; color: #9ca3af;
    text-transform: uppercase; letter-spacing: 0.5px;
    margin-bottom: 3px;
}
.detail-kv-value {
    font-size: 0.85rem; font-weight: 600; color: #1a1a2e;
}
.checklist-row {
    display: flex; align-items: center; gap: 10px;
    padding: 8px 0; border-bottom: 1px solid #f3f4f8;
    font-size: 0.82rem;
}
.checklist-row:last-child { border-bottom: none; }
.check-dot {
    width: 18px; height: 18px; border-radius: 5px;
    display: flex; align-items: center;
    justify-content: center; font-size: 0.65rem;
    font-weight: 700; flex-shrink: 0;
}
.cd-req  { background: #fee2e2; color: #991b1b; }
.cd-ok   { background: #dcfce7; color: #166534; }
.cd-opt  { background: #f3f4f8; color: #9ca3af; }
.check-label { flex: 1; color: #374151; }
.check-status { font-size: 0.7rem; color: #9ca3af; }
.link-row { display: flex; gap: 8px; margin-top: 14px; }
.link-btn {
    flex: 1; text-align: center;
    padding: 9px 12px; border-radius: 8px;
    border: 1px solid #e8eaf0; background: #fff;
    font-size: 0.8rem; color: #1a56db; font-weight: 500;
    text-decoration: none; transition: all 0.12s;
}
.link-btn:hover { background: #eff4ff; border-color: #bfdbfe; }
.note-box {
    background: #fffbeb; border: 1px solid #fde68a;
    border-radius: 8px; padding: 10px 14px;
    font-size: 0.8rem; color: #92400e; margin-top: 12px;
}
.primary-btn {
    width: 100%; padding: 10px;
    background: #1a56db; color: #fff;
    border: none; border-radius: 8px;
    font-size: 0.85rem; font-weight: 600;
    cursor: pointer; margin-top: 14px;
    font-family: 'Inter', sans-serif;
}
.primary-btn:hover { background: #1648c0; }

/* ── KANBAN ── */
.kanban-wrap {
    display: flex; gap: 14px;
    overflow-x: auto; padding-bottom: 8px;
}
.kanban-col {
    min-width: 210px; flex: 1;
    background: #f8f9fb;
    border-radius: 12px; padding: 14px;
}
.kanban-col-hdr {
    display: flex; align-items: center;
    justify-content: space-between;
    margin-bottom: 12px;
}
.kanban-col-title {
    font-size: 0.8rem; font-weight: 600; color: #4b5563;
}
.kanban-cnt {
    font-size: 0.7rem; font-weight: 600;
    background: #fff; color: #6b7280;
    border-radius: 8px; padding: 1px 7px;
    border: 1px solid #e8eaf0;
}
.kanban-card {
    background: #fff;
    border: 1px solid #e8eaf0;
    border-radius: 9px; padding: 11px 12px;
    margin-bottom: 8px; cursor: pointer;
    transition: all 0.12s;
}
.kanban-card:hover {
    border-color: #bfdbfe;
    box-shadow: 0 1px 6px rgba(26,86,219,0.07);
}
.kc-title {
    font-size: 0.78rem; font-weight: 600;
    color: #1a1a2e; line-height: 1.3;
    margin-bottom: 5px;
}
.kc-org { font-size: 0.7rem; color: #9ca3af; margin-bottom: 6px; }
.kc-deadline {
    font-size: 0.68rem; font-weight: 600;
    padding: 2px 7px; border-radius: 8px;
    display: inline-block;
}
.kd-red  { background: #fee2e2; color: #991b1b; }
.kd-amb  { background: #fef3c7; color: #92400e; }
.kd-grn  { background: #dcfce7; color: #166534; }

/* ── ALERTAS ── */
.alert-card {
    display: flex; gap: 12px;
    background: #fff; border: 1px solid #e8eaf0;
    border-radius: 10px; padding: 13px 16px;
    margin-bottom: 8px; align-items: flex-start;
}
.alert-dot {
    width: 8px; height: 8px; border-radius: 50%;
    flex-shrink: 0; margin-top: 5px;
}
.ad-red   { background: #ef4444; }
.ad-amber { background: #f59e0b; }
.ad-blue  { background: #3b82f6; }
.alert-body { flex: 1; }
.alert-text { font-size: 0.82rem; color: #1a1a2e; line-height: 1.4; }
.alert-time { font-size: 0.72rem; color: #9ca3af; margin-top: 3px; }

/* ── PERFIL ── */
.profile-grid {
    display: grid; grid-template-columns: 1fr 1fr; gap: 14px;
}
.profile-card {
    background: #fff; border: 1px solid #e8eaf0;
    border-radius: 12px; padding: 18px 20px;
}
.profile-card h3 {
    font-size: 0.85rem; font-weight: 600;
    color: #1a1a2e; margin-bottom: 14px;
}
.chip-wrap { display: flex; flex-wrap: wrap; gap: 7px; }
.chip {
    padding: 5px 12px; border-radius: 14px;
    font-size: 0.75rem; font-weight: 500;
    border: 1px solid #e8eaf0; color: #6b7280;
    background: #fff; cursor: pointer; transition: all 0.12s;
}
.chip:hover { border-color: #1a56db; color: #1a56db; }
.chip.on {
    background: #eff4ff; color: #1a56db;
    border-color: #bfdbfe; font-weight: 600;
}

/* ── STATS CARDS ── */
.stats-row {
    display: grid; grid-template-columns: repeat(4, 1fr);
    gap: 12px; margin-bottom: 20px;
}
.stat-card {
    background: #fff; border: 1px solid #e8eaf0;
    border-radius: 10px; padding: 14px 16px;
}
.stat-lbl {
    font-size: 0.68rem; color: #9ca3af;
    text-transform: uppercase; letter-spacing: 0.6px;
    margin-bottom: 6px;
}
.stat-val {
    font-size: 1.5rem; font-weight: 700; color: #1a1a2e;
    line-height: 1;
}
.stat-sub { font-size: 0.72rem; margin-top: 4px; }
.sub-green { color: #16a34a; }
.sub-amber { color: #d97706; }

/* ── SECTION TITLE ── */
.section-hdr {
    display: flex; align-items: center;
    justify-content: space-between; margin-bottom: 14px;
}
.section-title {
    font-size: 0.95rem; font-weight: 700; color: #1a1a2e;
}
.section-action {
    font-size: 0.78rem; color: #1a56db; font-weight: 500;
    cursor: pointer;
}

/* ── EMPTY STATE ── */
.empty {
    text-align: center; padding: 48px 20px;
    color: #9ca3af; font-size: 0.85rem;
}

/* ── STREAMLIT OVERRIDES ── */
.stTextInput > div > div > input {
    border-radius: 8px !important;
    border: 1px solid #e8eaf0 !important;
    font-size: 0.85rem !important;
    font-family: 'Inter', sans-serif !important;
    background: #fff !important;
    color: #1a1a2e !important;
    padding: 8px 12px !important;
}
.stTextInput > div > div > input:focus {
    border-color: #1a56db !important;
    box-shadow: 0 0 0 3px rgba(26,86,219,0.1) !important;
}
.stSelectbox > div > div {
    border-radius: 8px !important;
    border: 1px solid #e8eaf0 !important;
    font-size: 0.82rem !important;
    background: #fff !important;
}
.stMultiSelect > div > div {
    border-radius: 8px !important;
    border: 1px solid #e8eaf0 !important;
}
.stButton > button {
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
    transition: all 0.15s !important;
}
div[data-testid="stHorizontalBlock"] { gap: 10px !important; }
.stTabs [data-baseweb="tab-list"] {
    gap: 2px !important;
    background: #f3f4f8 !important;
    border-radius: 10px !important;
    padding: 4px !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    padding: 6px 16px !important;
    color: #6b7280 !important;
}
.stTabs [aria-selected="true"] {
    background: #fff !important;
    color: #1a56db !important;
    font-weight: 600 !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.08) !important;
}
.stTabs [data-baseweb="tab-panel"] {
    padding: 16px 0 0 0 !important;
}
div[data-testid="column"] { padding: 0 !important; }
.stDownloadButton > button {
    background: #fff !important;
    color: #1a56db !important;
    border: 1px solid #bfdbfe !important;
}
.stDownloadButton > button:hover {
    background: #eff4ff !important;
}
.stCheckbox > label { font-size: 0.82rem !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────────────────────────────────────
if "pagina" not in st.session_state:
    st.session_state.pagina = "explorar"
if "detalle_id" not in st.session_state:
    st.session_state.detalle_id = None
if "seguimiento" not in st.session_state:
    st.session_state.seguimiento = {
        "Evaluando": ["L002"],
        "En preparación": ["L005", "L010"],
        "Presentada": ["L001"],
        "Adjudicada": [],
    }
if "mercado" not in st.session_state:
    st.session_state.mercado = "arg"
if "juris_filtro" not in st.session_state:
    st.session_state.juris_filtro = "Todas"
if "rubro_filtro" not in st.session_state:
    st.session_state.rubro_filtro = "Todos"
if "chips_rubros" not in st.session_state:
    st.session_state.chips_rubros = ["Construcción", "Obras públicas"]
if "chips_juris" not in st.session_state:
    st.session_state.chips_juris = ["Nacional", "Pcia. Bs. As."]
if "chips_hab" not in st.session_state:
    st.session_state.chips_hab = ["SIPRO vigente", "Registro PBA"]

# ─────────────────────────────────────────────────────────────────────────────
#  DATOS
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data
def cargar_licitaciones():
    hoy = date.today()
    return [
        dict(id="L001", title="Equipamiento informático para organismos nacionales",
             org="COMPR.AR – Min. Economía", rubro="Tecnología", juris="Nacional",
             estado="Vigente", monto=85_000_000, dias=12,
             sipro=True, visita=False, garantia=True,
             tram_prev="SIPRO, Certificado Fiscal AFIP",
             tram_post="Garantía adjudicación 10%",
             fuente="https://www.argentina.gob.ar/comprargob",
             pliego="https://www.argentina.gob.ar/comprargob",
             notas="Requiere habilitación ONTI"),
        dict(id="L002", title="Mantenimiento edificios públicos – Zona Sur",
             org="Gob. Buenos Aires – CONTRAT.AR", rubro="Construcción", juris="Pcia. Bs. As.",
             estado="Por vencer", monto=210_000_000, dias=5,
             sipro=False, visita=True, garantia=True,
             tram_prev="Registro Proveedores PBA, Experiencia acreditada",
             tram_post="Póliza caución, Acta inicio obra",
             fuente="https://contratar.gba.gob.ar",
             pliego="https://contratar.gba.gob.ar",
             notas="Visita obligatoria 3er día hábil"),
        dict(id="L003", title="Servicio de limpieza – Unidades de atención PAMI",
             org="PAMI – Instituto INSSJP", rubro="Servicios", juris="Nacional",
             estado="Vigente", monto=48_000_000, dias=20,
             sipro=True, visita=False, garantia=True,
             tram_prev="SIPRO, Seguro caución",
             tram_post="Acta de inicio, Seguro responsabilidad civil",
             fuente="https://licitaciones.pami.org.ar",
             pliego="https://licitaciones.pami.org.ar",
             notas="Sin visita previa requerida"),
        dict(id="L004", title="Provisión insumos médicos descartables – Hospitales CABA",
             org="GCBA – Ministerio de Salud", rubro="Salud", juris="CABA",
             estado="Vigente", monto=320_000_000, dias=30,
             sipro=False, visita=False, garantia=True,
             tram_prev="Registro GCBA, Habilitación ANMAT",
             tram_post="Factura electrónica CAE, Remito firmado",
             fuente="https://buenosaires.gob.ar",
             pliego="https://buenosaires.gob.ar",
             notas="Requiere ANMAT para productos médicos"),
        dict(id="L005", title="Transporte de personal a plantas industriales – Patagonia",
             org="YPF S.A. – Compras Corporativas", rubro="Servicios", juris="Nacional",
             estado="Por vencer", monto=95_000_000, dias=8,
             sipro=False, visita=True, garantia=True,
             tram_prev="Alta portal YPF, Seguro específico, Licencias",
             tram_post="Informe mensual de servicio, Factura A",
             fuente="https://compras.ypf.com",
             pliego="https://compras.ypf.com",
             notas="Vehículos hasta 5 años de antigüedad"),
        dict(id="L006", title="Mobiliario escolar – Ciclo lectivo 2026",
             org="Gob. Córdoba – Compras y Contrataciones", rubro="Servicios", juris="Córdoba",
             estado="Cerrada", monto=67_000_000, dias=-3,
             sipro=False, visita=False, garantia=True,
             tram_prev="Registro proveedores Córdoba",
             tram_post="Acta recepción definitiva",
             fuente="https://compras.cba.gov.ar",
             pliego="https://compras.cba.gov.ar",
             notas="Ya cerrada – solo referencia"),
        dict(id="L007", title="Red de agua potable – Lavalle Norte",
             org="Gob. Mendoza – Obras Públicas", rubro="Construcción", juris="Mendoza",
             estado="Vigente", monto=580_000_000, dias=45,
             sipro=False, visita=True, garantia=True,
             tram_prev="Registro IREY Mendoza, Capacidad técnica, Fondo reparo",
             tram_post="Seguro todo riesgo construcción, Libro de obra",
             fuente="https://licitaciones.mendoza.gov.ar",
             pliego="https://licitaciones.mendoza.gov.ar",
             notas="Visita de obra OBLIGATORIA con certificación"),
        dict(id="L008", title="Provisión alimentos frescos – Comedores escolares Nación",
             org="Min. Educación Nación", rubro="Alimentos", juris="Nacional",
             estado="Vigente", monto=130_000_000, dias=18,
             sipro=True, visita=False, garantia=True,
             tram_prev="SIPRO, Habilitación SENASA, Cert. bromatológico",
             tram_post="Remito por entrega, Factura mensual",
             fuente="https://www.argentina.gob.ar",
             pliego="https://www.argentina.gob.ar",
             notas="Requiere SENASA y bromatología"),
        dict(id="L009", title="Servicio de seguridad privada – Edificios Nación",
             org="Min. Seguridad – Secretaría General", rubro="Servicios", juris="Nacional",
             estado="Vigente", monto=75_000_000, dias=22,
             sipro=True, visita=True, garantia=True,
             tram_prev="SIPRO, Habilitación Min. Seguridad PBA",
             tram_post="Planillas de servicio mensuales",
             fuente="https://www.argentina.gob.ar",
             pliego="https://www.argentina.gob.ar",
             notas="Personal con certificación habilitante"),
        dict(id="L010", title="Consultoría gestión de proyectos de infraestructura",
             org="Ministerio de Infraestructura Nación", rubro="Construcción", juris="Nacional",
             estado="Por vencer", monto=42_000_000, dias=4,
             sipro=True, visita=False, garantia=False,
             tram_prev="SIPRO, CV equipo técnico, Propuesta metodológica",
             tram_post="Informes de avance quincenales",
             fuente="https://www.argentina.gob.ar",
             pliego="https://www.argentina.gob.ar",
             notas="Equipo mínimo: 3 profesionales con 5 años exp."),
    ]

LICS = cargar_licitaciones()

def fmt_monto(n):
    return f"${n:,.0f}".replace(",", ".")

def dias_info(d):
    if d < 0:   return ("Cerrada",      "tag-gray",  "urg-gray")
    if d == 0:  return ("Vence hoy",    "tag-red",   "urg-red")
    if d <= 7:  return (f"{d}d rest.",  "tag-red",   "urg-red")
    if d <= 15: return (f"{d}d rest.",  "tag-amber", "urg-amber")
    return              (f"{d}d rest.", "tag-green", "urg-green")

def estado_tag(e):
    m = {"Vigente": "tag-green", "Por vencer": "tag-amber", "Cerrada": "tag-gray"}
    return m.get(e, "tag-gray")

def kd_class(d):
    if d <= 7:  return "kd-red"
    if d <= 15: return "kd-amb"
    return "kd-grn"

# ─────────────────────────────────────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def ids_en_seguimiento():
    ids = set()
    for lista in st.session_state.seguimiento.values():
        ids.update(lista)
    return ids

def agregar_seguimiento(lid):
    if lid not in ids_en_seguimiento():
        st.session_state.seguimiento["Evaluando"].append(lid)
        st.success("✅ Licitación agregada a tu tablero de seguimiento.")
    else:
        st.info("Esta licitación ya está en tu seguimiento.")

# ─────────────────────────────────────────────────────────────────────────────
#  TOPBAR
# ─────────────────────────────────────────────────────────────────────────────
total_seg = len(ids_en_seguimiento())

st.markdown(f"""
<div class="topbar">
  <div class="topbar-logo">
    <div class="logo-box">L</div>
    LicitAR
  </div>
  <div class="topbar-nav" id="topnav"></div>
  <div class="topbar-right">
    <span class="update-badge">🟢 Actualizado hace 2h</span>
    <div class="avatar" title="Mi cuenta">AC</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Navegación con botones de Streamlit reales
nav_col1, nav_col2, nav_col3, nav_col4, nav_col5 = st.columns([1, 1, 1, 1, 8])
with nav_col1:
    if st.button("🔍 Explorar", key="nav_exp",
                 type="primary" if st.session_state.pagina == "explorar" else "secondary"):
        st.session_state.pagina = "explorar"
        st.session_state.detalle_id = None
        st.rerun()
with nav_col2:
    if st.button(f"📋 Seguimiento ({total_seg})", key="nav_seg",
                 type="primary" if st.session_state.pagina == "seguimiento" else "secondary"):
        st.session_state.pagina = "seguimiento"
        st.session_state.detalle_id = None
        st.rerun()
with nav_col3:
    if st.button("🔔 Alertas (5)", key="nav_ale",
                 type="primary" if st.session_state.pagina == "alertas" else "secondary"):
        st.session_state.pagina = "alertas"
        st.session_state.detalle_id = None
        st.rerun()
with nav_col4:
    if st.button("👤 Mi perfil", key="nav_per",
                 type="primary" if st.session_state.pagina == "perfil" else "secondary"):
        st.session_state.pagina = "perfil"
        st.session_state.detalle_id = None
        st.rerun()

st.markdown("<div style='margin-top:8px'></div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
#  LAYOUT DE DOS COLUMNAS: sidebar + contenido
# ─────────────────────────────────────────────────────────────────────────────
sidebar_col, main_col = st.columns([1, 5])

# ═══════════════════════════════════════════════════════════════
#  SIDEBAR IZQUIERDO
# ═══════════════════════════════════════════════════════════════
with sidebar_col:
    st.markdown("""
    <div style="background:#fff;border:1px solid #e8eaf0;border-radius:12px;padding:16px 12px;">
    """, unsafe_allow_html=True)

    st.markdown("**🌎 Mercado**")
    mercado = st.radio("Mercado", ["🇦🇷 Argentina", "🇧🇷 Brasil", "🌎 Internacional"],
                       index=0, label_visibility="collapsed", key="rad_mercado")

    st.markdown("---")
    st.markdown("**📍 Jurisdicción**")
    juris_opciones = ["Todas", "Nacional", "CABA", "Pcia. Bs. As.", "Córdoba", "Mendoza"]
    juris_sel = st.radio("Jurisdicción", juris_opciones,
                         index=juris_opciones.index(st.session_state.juris_filtro),
                         label_visibility="collapsed", key="rad_juris")
    st.session_state.juris_filtro = juris_sel

    st.markdown("---")
    st.markdown("**🏷️ Rubro**")
    rubro_opciones = ["Todos", "Tecnología", "Construcción", "Salud", "Servicios", "Alimentos"]
    rubro_sel = st.radio("Rubro", rubro_opciones,
                         index=rubro_opciones.index(st.session_state.rubro_filtro),
                         label_visibility="collapsed", key="rad_rubro")
    st.session_state.rubro_filtro = rubro_sel

    st.markdown("---")
    st.markdown("**⚡ Mi seguimiento**")
    n_seg = len(ids_en_seguimiento())
    st.markdown(f"""
    <div class="sidebar-link" style="cursor:default">
      📋 En preparación
      <span class="sidebar-badge sb-blue">{len(st.session_state.seguimiento.get('En preparación',[]))}</span>
    </div>
    <div class="sidebar-link" style="cursor:default">
      🔔 Alertas activas
      <span class="sidebar-badge sb-red">5</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
#  CONTENIDO PRINCIPAL
# ═══════════════════════════════════════════════════════════════
with main_col:

    # ──────────────────────────────────────────────────
    #  PÁGINA: EXPLORAR
    # ──────────────────────────────────────────────────
    if st.session_state.pagina == "explorar":

        # Hero counter
        st.markdown("""
        <div class="counter-hero">
          <div class="hero-left">
            <h2>Encontrá miles de oportunidades para tu empresa</h2>
            <p>Portal centralizado · Nacional y provincial · Actualizado 24hs</p>
          </div>
          <div class="hero-counters">
            <div class="hero-counter">
              <div class="hero-counter-num">1.248</div>
              <div class="hero-counter-lbl">Licitaciones publicadas</div>
            </div>
            <div class="hero-counter">
              <div class="hero-counter-num">34</div>
              <div class="hero-counter-lbl">Nuevas hoy</div>
            </div>
            <div class="hero-counter">
              <div class="hero-counter-num">892</div>
              <div class="hero-counter-lbl">Potenciales clientes</div>
            </div>
            <div class="hero-counter">
              <div class="hero-counter-num">156</div>
              <div class="hero-counter-lbl">Organismos activos</div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # Market tabs
        st.markdown("""
        <div class="market-tabs">
          <div class="market-tab active">🇦🇷 Argentina</div>
          <div class="market-tab">🇧🇷 Brasil</div>
          <div class="market-tab">🌎 Internacional</div>
        </div>
        """, unsafe_allow_html=True)

        # Filtros
        fc1, fc2, fc3, fc4 = st.columns([3, 1.5, 1.5, 1])
        with fc1:
            busqueda = st.text_input("", placeholder="🔍  Buscar por nombre, organismo, rubro...",
                                     label_visibility="collapsed", key="search_main")
        with fc2:
            f_estado = st.selectbox("Estado", ["Todos", "Vigente", "Por vencer", "Cerrada"],
                                    label_visibility="collapsed", key="sel_estado")
        with fc3:
            f_monto = st.selectbox("Monto", ["Cualquier monto", "Hasta $50M", "$50M–$200M", "Más de $200M"],
                                   label_visibility="collapsed", key="sel_monto")
        with fc4:
            limpiar = st.button("✕ Limpiar", key="btn_limpiar")
            if limpiar:
                st.session_state.juris_filtro = "Todas"
                st.session_state.rubro_filtro = "Todos"
                st.rerun()

        # Aplicar filtros
        resultado = list(LICS)
        if busqueda:
            q = busqueda.lower()
            resultado = [l for l in resultado if
                         q in l["title"].lower() or
                         q in l["org"].lower() or
                         q in l["rubro"].lower()]
        if f_estado != "Todos":
            resultado = [l for l in resultado if l["estado"] == f_estado]
        if f_monto == "Hasta $50M":
            resultado = [l for l in resultado if l["monto"] <= 50_000_000]
        elif f_monto == "$50M–$200M":
            resultado = [l for l in resultado if 50_000_000 < l["monto"] <= 200_000_000]
        elif f_monto == "Más de $200M":
            resultado = [l for l in resultado if l["monto"] > 200_000_000]
        if st.session_state.juris_filtro != "Todas":
            resultado = [l for l in resultado if l["juris"] == st.session_state.juris_filtro]
        if st.session_state.rubro_filtro != "Todos":
            resultado = [l for l in resultado if l["rubro"] == st.session_state.rubro_filtro]

        resultado.sort(key=lambda x: x["dias"])

        # Header de resultados
        ya_seg = ids_en_seguimiento()
        st.markdown(f"""
        <div class="results-header">
          <span class="results-count">{len(resultado)} licitaciones encontradas</span>
          <span class="results-sort">Ordenado por fecha de apertura</span>
        </div>
        """, unsafe_allow_html=True)

        # Panel de detalle si hay uno seleccionado
        if st.session_state.detalle_id:
            lic = next((l for l in LICS if l["id"] == st.session_state.detalle_id), None)
            if lic:
                dl_txt, dl_tag, dl_urg = dias_info(lic["dias"])
                checklist = [
                    ("Inscripción SIPRO vigente", lic["sipro"]),
                    ("Visita técnica requerida",  lic["visita"]),
                    ("Garantía de oferta",         lic["garantia"]),
                    ("Pliego descargado y leído",  None),
                    ("Trámites previos iniciados", None),
                ]
                check_html = ""
                for nom, req in checklist:
                    if req is True:
                        dot_cls, dot_txt, status = "cd-req", "!", "Requerido"
                    elif req is False:
                        dot_cls, dot_txt, status = "cd-opt", "–", "No requerido"
                    else:
                        dot_cls, dot_txt, status = "cd-ok", "?", "Verificar"
                    check_html += f"""
                    <div class="checklist-row">
                      <span class="check-dot {dot_cls}">{dot_txt}</span>
                      <span class="check-label">{nom}</span>
                      <span class="check-status">{status}</span>
                    </div>"""

                note_html = f'<div class="note-box">⚠️ {lic["notas"]}</div>' if lic["notas"] else ""
                st.markdown(f"""
                <div class="detail-overlay">
                  <div style="display:flex;justify-content:space-between;align-items:flex-start">
                    <div style="flex:1">
                      <div class="detail-title">{lic["title"]}</div>
                      <div class="detail-org">{lic["org"]} · {lic["juris"]}</div>
                      <div class="lic-tags">
                        <span class="tag {estado_tag(lic['estado'])}">{lic['estado']}</span>
                        <span class="tag tag-blue">{lic['rubro']}</span>
                        <span class="tag {dl_tag}">{dl_txt}</span>
                      </div>
                    </div>
                  </div>
                  <div class="detail-grid">
                    <div class="detail-kv"><div class="detail-kv-label">Monto estimado</div>
                      <div class="detail-kv-value">{fmt_monto(lic['monto'])}</div></div>
                    <div class="detail-kv"><div class="detail-kv-label">Días para apertura</div>
                      <div class="detail-kv-value">{lic['dias']}d</div></div>
                    <div class="detail-kv"><div class="detail-kv-label">Jurisdicción</div>
                      <div class="detail-kv-value">{lic['juris']}</div></div>
                    <div class="detail-kv"><div class="detail-kv-label">Rubro</div>
                      <div class="detail-kv-value">{lic['rubro']}</div></div>
                  </div>
                  <div style="margin-bottom:12px">
                    <div style="font-size:0.75rem;font-weight:600;color:#9ca3af;text-transform:uppercase;
                                letter-spacing:0.5px;margin-bottom:8px">Checklist de requisitos</div>
                    {check_html}
                  </div>
                  <div style="margin-bottom:12px">
                    <div style="font-size:0.75rem;font-weight:600;color:#9ca3af;text-transform:uppercase;
                                letter-spacing:0.5px;margin-bottom:6px">Trámites previos</div>
                    <div style="font-size:0.82rem;color:#374151">{lic['tram_prev']}</div>
                  </div>
                  <div style="margin-bottom:12px">
                    <div style="font-size:0.75rem;font-weight:600;color:#9ca3af;text-transform:uppercase;
                                letter-spacing:0.5px;margin-bottom:6px">Trámites posteriores</div>
                    <div style="font-size:0.82rem;color:#374151">{lic['tram_post']}</div>
                  </div>
                  {note_html}
                  <div class="link-row">
                    <a class="link-btn" href="{lic['fuente']}" target="_blank">🌐 Fuente oficial</a>
                    <a class="link-btn" href="{lic['pliego']}" target="_blank">📄 Descargar pliego</a>
                  </div>
                </div>
                """, unsafe_allow_html=True)

                dcol1, dcol2 = st.columns([1, 1])
                with dcol1:
                    if st.button("✕ Cerrar detalle", key="close_det"):
                        st.session_state.detalle_id = None
                        st.rerun()
                with dcol2:
                    if st.button("➕ Agregar a seguimiento", key="add_from_det", type="primary"):
                        agregar_seguimiento(st.session_state.detalle_id)

                st.markdown("---")

        # Cards de licitaciones
        if not resultado:
            st.markdown('<div class="empty">No se encontraron licitaciones con esos filtros.</div>',
                        unsafe_allow_html=True)
        else:
            for lic in resultado:
                dl_txt, dl_tag, dl_urg = dias_info(lic["dias"])
                sipro_tag  = '<span class="tag tag-purple">SIPRO</span>' if lic["sipro"] else ""
                visita_tag = '<span class="tag tag-amber">Visita req.</span>' if lic["visita"] else ""
                follow_cls = "act-btn follow" if lic["id"] in ya_seg else "act-btn"
                follow_txt = "✓ Siguiendo" if lic["id"] in ya_seg else "+ Seguir"

                st.markdown(f"""
                <div class="lic-card">
                  <div class="lic-card-top">
                    <div>
                      <div class="lic-title">{lic['title']}</div>
                      <div class="lic-org">{lic['org']} · {lic['juris']}</div>
                    </div>
                    <div class="lic-right">
                      <div class="lic-amount">{fmt_monto(lic['monto'])}</div>
                      <div class="lic-days">Apertura en {lic['dias']}d</div>
                    </div>
                  </div>
                  <div class="lic-tags">
                    <span class="tag {estado_tag(lic['estado'])}">{lic['estado']}</span>
                    <span class="tag tag-blue">{lic['rubro']}</span>
                    <span class="tag {dl_tag}">{dl_txt}</span>
                    {sipro_tag}{visita_tag}
                  </div>
                  <div class="urgency-strip {dl_urg}"></div>
                </div>
                """, unsafe_allow_html=True)

                bc1, bc2, bc3 = st.columns([1, 1, 6])
                with bc1:
                    if st.button(follow_txt, key=f"follow_{lic['id']}"):
                        agregar_seguimiento(lic["id"])
                        st.rerun()
                with bc2:
                    if st.button("Ver detalle →", key=f"det_{lic['id']}"):
                        st.session_state.detalle_id = lic["id"]
                        st.rerun()

        # Exportar
        st.markdown("---")
        df_export = pd.DataFrame([
            {
                "ID": l["id"], "Licitación": l["title"], "Organismo": l["org"],
                "Rubro": l["rubro"], "Jurisdicción": l["juris"], "Estado": l["estado"],
                "Monto": fmt_monto(l["monto"]), "Días": l["dias"],
                "SIPRO": l["sipro"], "Visita": l["visita"],
                "Fuente": l["fuente"], "Pliego": l["pliego"],
                "Trámites previos": l["tram_prev"], "Trámites posteriores": l["tram_post"],
            }
            for l in resultado
        ])
        csv = df_export.to_csv(index=False, encoding="utf-8-sig")
        st.download_button(
            "⬇️ Exportar tabla filtrada a CSV",
            data=csv,
            file_name="licitaciones_ar.csv",
            mime="text/csv",
        )

    # ──────────────────────────────────────────────────
    #  PÁGINA: SEGUIMIENTO (KANBAN)
    # ──────────────────────────────────────────────────
    elif st.session_state.pagina == "seguimiento":

        st.markdown("""
        <div class="section-hdr">
          <span class="section-title">📋 Mi tablero de seguimiento</span>
        </div>
        """, unsafe_allow_html=True)

        if st.button("+ Agregar licitación", key="btn_add_lic"):
            st.session_state.pagina = "explorar"
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)

        COLS_KANBAN = ["Evaluando", "En preparación", "Presentada", "Adjudicada"]
        kcols = st.columns(4)

        for ci, col_name in enumerate(COLS_KANBAN):
            ids_col = st.session_state.seguimiento.get(col_name, [])
            lics_col = [l for l in LICS if l["id"] in ids_col]

            with kcols[ci]:
                st.markdown(f"""
                <div class="kanban-col">
                  <div class="kanban-col-hdr">
                    <span class="kanban-col-title">{col_name}</span>
                    <span class="kanban-cnt">{len(lics_col)}</span>
                  </div>
                """, unsafe_allow_html=True)

                for lic in lics_col:
                    dl_txt, _, _ = dias_info(lic["dias"])
                    kd = kd_class(lic["dias"])
                    st.markdown(f"""
                    <div class="kanban-card">
                      <div class="kc-title">{lic['title'][:55]}{'…' if len(lic['title'])>55 else ''}</div>
                      <div class="kc-org">{lic['org'].split('–')[0].strip()}</div>
                      <span class="kc-deadline {kd}">{dl_txt}</span>
                    </div>
                    """, unsafe_allow_html=True)

                    # Mover a otra columna
                    otros = [c for c in COLS_KANBAN if c != col_name]
                    mover_a = st.selectbox(
                        f"Mover {lic['id']}",
                        ["— mover a —"] + otros,
                        label_visibility="collapsed",
                        key=f"mv_{col_name}_{lic['id']}"
                    )
                    if mover_a != "— mover a —":
                        st.session_state.seguimiento[col_name].remove(lic["id"])
                        st.session_state.seguimiento[mover_a].append(lic["id"])
                        st.rerun()

                st.markdown("</div>", unsafe_allow_html=True)

                if not lics_col:
                    st.markdown(f"<div class='empty' style='padding:20px;font-size:0.75rem'>Vacío</div>",
                                unsafe_allow_html=True)

    # ──────────────────────────────────────────────────
    #  PÁGINA: ALERTAS
    # ──────────────────────────────────────────────────
    elif st.session_state.pagina == "alertas":

        st.markdown("""
        <div class="section-hdr">
          <span class="section-title">🔔 Centro de alertas</span>
        </div>
        """, unsafe_allow_html=True)

        ALERTAS = [
            ("red",   "⚡ Quedan 5 días para la apertura de «Mantenimiento edificios – Zona Sur» (L002). Revisá el checklist antes de presentarte.", "Hace 1h"),
            ("red",   "⚡ La licitación L010 (Consultoría Infraestructura) vence en 4 días. Todavía no presentaste oferta.", "Hace 2h"),
            ("amber", "📋 Nueva licitación compatible con tu perfil: «Provisión alimentos frescos» – Min. Educación ($130M).", "Hace 3h"),
            ("blue",  "🆕 Se publicaron 12 nuevas licitaciones en Pcia. Bs. As. que coinciden con tus rubros seleccionados.", "Hace 5h"),
            ("amber", "📋 SIPRO: Tu inscripción vence en 45 días. Renovar antes de presentarte a licitaciones nacionales.", "Hace 8h"),
            ("blue",  "🆕 Mendoza publicó 3 nuevas licitaciones de Construcción esta semana.", "Hace 1d"),
        ]

        tabs_al = st.tabs(["Todas (6)", "Sin leer (5)", "Vencimientos (2)", "Nuevas (3)"])
        with tabs_al[0]:
            for dot, txt, time in ALERTAS:
                st.markdown(f"""
                <div class="alert-card">
                  <div class="alert-dot ad-{dot}"></div>
                  <div class="alert-body">
                    <div class="alert-text">{txt}</div>
                    <div class="alert-time">{time}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

        with tabs_al[1]:
            for dot, txt, time in ALERTAS[:5]:
                st.markdown(f"""
                <div class="alert-card">
                  <div class="alert-dot ad-{dot}"></div>
                  <div class="alert-body">
                    <div class="alert-text">{txt}</div>
                    <div class="alert-time">{time}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

        with tabs_al[2]:
            for dot, txt, time in [a for a in ALERTAS if a[0] == "red"]:
                st.markdown(f"""
                <div class="alert-card">
                  <div class="alert-dot ad-{dot}"></div>
                  <div class="alert-body">
                    <div class="alert-text">{txt}</div>
                    <div class="alert-time">{time}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

        with tabs_al[3]:
            for dot, txt, time in [a for a in ALERTAS if a[0] == "blue"]:
                st.markdown(f"""
                <div class="alert-card">
                  <div class="alert-dot ad-{dot}"></div>
                  <div class="alert-body">
                    <div class="alert-text">{txt}</div>
                    <div class="alert-time">{time}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("**⚙️ Configurar alertas automáticas**")
        ac1, ac2 = st.columns(2)
        with ac1:
            st.checkbox("Alertas de vencimiento (7 días antes)", value=True)
            st.checkbox("Nuevas licitaciones de mi rubro", value=True)
            st.checkbox("Cambios en licitaciones en seguimiento", value=True)
        with ac2:
            st.checkbox("Resumen semanal por email", value=False)
            st.checkbox("Alertas de SIPRO y habilitaciones", value=True)
            st.checkbox("Nuevas publicaciones provinciales", value=False)

    # ──────────────────────────────────────────────────
    #  PÁGINA: PERFIL
    # ──────────────────────────────────────────────────
    elif st.session_state.pagina == "perfil":

        st.markdown("""
        <div class="section-hdr">
          <span class="section-title">👤 Mi perfil de empresa</span>
        </div>
        """, unsafe_allow_html=True)

        tabs_p = st.tabs(["Datos de empresa", "Rubros de interés", "Jurisdicciones", "Habilitaciones"])

        with tabs_p[0]:
            pc1, pc2 = st.columns(2)
            with pc1:
                st.text_input("Razón social", value="Acme Construcciones S.A.")
                st.text_input("CUIT", value="30-71234567-8")
                st.selectbox("Provincia principal",
                             ["Buenos Aires", "CABA", "Córdoba", "Mendoza", "Santa Fe"])
            with pc2:
                st.selectbox("Capacidad financiera estimada",
                             ["Hasta $50M", "$50M – $200M", "Más de $200M"], index=1)
                st.text_input("Email de contacto", value="licitaciones@acme.com.ar")
                st.text_input("Teléfono", value="+54 11 4567-8901")

            if st.button("💾 Guardar datos", type="primary"):
                st.success("✅ Datos guardados correctamente.")

        with tabs_p[1]:
            st.markdown("**Seleccioná los rubros para recibir alertas personalizadas:**")
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

            RUBROS_DISP = ["Construcción", "Obras públicas", "Tecnología", "Servicios",
                           "Salud", "Alimentos", "Transporte", "Limpieza", "Mobiliario",
                           "Energía", "Consultoría", "Seguridad"]

            cols_r = st.columns(4)
            for i, r in enumerate(RUBROS_DISP):
                with cols_r[i % 4]:
                    val = r in st.session_state.chips_rubros
                    check = st.checkbox(r, value=val, key=f"rb_{r}")
                    if check and r not in st.session_state.chips_rubros:
                        st.session_state.chips_rubros.append(r)
                    elif not check and r in st.session_state.chips_rubros:
                        st.session_state.chips_rubros.remove(r)

            st.info(f"✅ Rubros seleccionados: {', '.join(st.session_state.chips_rubros) or 'Ninguno'}")

        with tabs_p[2]:
            st.markdown("**Seleccioná las jurisdicciones donde querés recibir oportunidades:**")
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

            JURIS_DISP = ["Nacional", "CABA", "Pcia. Bs. As.", "Córdoba", "Mendoza",
                          "Santa Fe", "Tucumán", "Salta", "Misiones", "Neuquén"]

            cols_j = st.columns(3)
            for i, j in enumerate(JURIS_DISP):
                with cols_j[i % 3]:
                    val = j in st.session_state.chips_juris
                    check = st.checkbox(j, value=val, key=f"jur_{j}")
                    if check and j not in st.session_state.chips_juris:
                        st.session_state.chips_juris.append(j)
                    elif not check and j in st.session_state.chips_juris:
                        st.session_state.chips_juris.remove(j)

            st.info(f"✅ Jurisdicciones seleccionadas: {', '.join(st.session_state.chips_juris) or 'Ninguna'}")

        with tabs_p[3]:
            st.markdown("**Indicá qué habilitaciones y registros tenés activos:**")
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

            HAB_DISP = ["SIPRO vigente", "Registro PBA", "IREY Mendoza", "Registro GCBA",
                        "Portal YPF", "Portal PAMI", "Habilitación ANMAT", "Habilitación SENASA",
                        "Certificado Fiscal AFIP", "Seguro caución activo"]

            cols_h = st.columns(2)
            for i, h in enumerate(HAB_DISP):
                with cols_h[i % 2]:
                    val = h in st.session_state.chips_hab
                    check = st.checkbox(h, value=val, key=f"hab_{h}")
                    if check and h not in st.session_state.chips_hab:
                        st.session_state.chips_hab.append(h)
                    elif not check and h in st.session_state.chips_hab:
                        st.session_state.chips_hab.remove(h)

            st.info(f"✅ Habilitaciones activas: {', '.join(st.session_state.chips_hab) or 'Ninguna'}")

# ─────────────────────────────────────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;color:#9ca3af;font-size:0.72rem;padding:20px;
            border-top:1px solid #e8eaf0;margin-top:24px;background:#fff">
  LicitAR · Prototipo · Datos de ejemplo —
  Conectar a COMPR.AR, CONTRAT.AR, PAMI y portales provinciales para datos reales.
</div>
""", unsafe_allow_html=True)
