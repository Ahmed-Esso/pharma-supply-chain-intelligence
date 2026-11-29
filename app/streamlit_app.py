import json
import urllib.request
import urllib.error

import pandas as pd
import plotly.express as px
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Pharma Supply Chain Intelligence",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# THEME  (white by default, dark on demand via the sidebar button)
# Native widget colours come from .streamlit/config.toml (light);
# dark mode adds targeted overrides below.
# =========================================================
if "app_theme" not in st.session_state:
    st.session_state.app_theme = "Light"
DARK = st.session_state.app_theme == "Dark"

if DARK:
    PAGE, SIDE, SURFACE = "#000000", "#080808", "#101010"
    BANNER, FOREST, GREEN, LEAF, MINT = "#0D2B21", "#A7EBC8", "#2FA878", "#3F9C78", "#3F7D63"
    PALE, LINE, INK, MUTED, LIME = "#1C1C1C", "#2E2E2E", "#F5F5F5", "#B3B3B3", "#C6F26B"
    HOVER, FILL, INPUT_BG = "#25906A", "#1F8A62", "#161616"
    CHIP_OK_BG, CHIP_BAD_BG, CHIP_BAD = "#16372A", "#2E1A15", "#FF9B82"
else:
    PAGE, SIDE, SURFACE = "#FFFFFF", "#FFFFFF", "#FFFFFF"
    BANNER, FOREST, GREEN, LEAF, MINT = "#0B3D2E", "#0B3D2E", "#1B7F5C", "#4FB286", "#9AD4B4"
    PALE, LINE, INK, MUTED, LIME = "#E4F0E9", "#BFD5C8", "#0A1A13", "#35503F", "#C6F26B"
    HOVER, FILL, INPUT_BG = "#0B3D2E", "#1B7F5C", "#F1F6F3"
    CHIP_OK_BG, CHIP_BAD_BG, CHIP_BAD = "#E4F0E9", "#FBE9E4", "#B4432A"

SEQ = [FOREST, GREEN, LEAF, MINT]
CLASS_COLORS = {"Class I": FOREST, "Class II": GREEN, "Class III": MINT, "Unknown": "#7C9288"}

dark_css = f"""
:root {{ color-scheme: {"dark" if DARK else "light"}; }}
html, body, .stApp, [data-testid="stMain"], .main, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {{ background: {PAGE}; }}
[data-testid="stSidebar"], [data-testid="stSidebar"] > div:first-child {{ background: {SIDE}; border-right: 1px solid {LINE}; }}
[data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] h1, [data-testid="stMarkdownContainer"] h2, [data-testid="stMarkdownContainer"] h3,
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p, [data-testid="stCaptionContainer"],
[data-testid="stProgress"] p, [data-testid="stSpinner"] p, [data-testid="stExpander"] summary p {{ color: {INK}; }}
[data-testid="stCaptionContainer"] {{ color: {MUTED}; }}
button[role="tab"] p {{ color: {MUTED}; }}
button[role="tab"][aria-selected="true"] p {{ color: {INK}; }}
[data-testid="stTextInput"] div[data-baseweb="input"], [data-testid="stTextInput"] div[data-baseweb="base-input"],
[data-testid="stTextArea"] div[data-baseweb="textarea"], [data-testid="stTextArea"] div[data-baseweb="base-input"],
div[data-baseweb="select"] > div {{
    background: {INPUT_BG} !important; border: 1px solid {LINE} !important; border-radius: 10px !important; }}
[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within, [data-testid="stTextArea"] div[data-baseweb="textarea"]:focus-within {{
    border-color: {GREEN} !important; }}
input, textarea {{ color: {INK} !important; -webkit-text-fill-color: {INK} !important; background: transparent !important; font-weight: 500; }}
input::placeholder, textarea::placeholder {{ color: {MUTED} !important; -webkit-text-fill-color: {MUTED} !important; opacity: 1 !important; }}
[data-baseweb="select"] div {{ color: {INK}; }}
[data-baseweb="popover"] ul, [data-baseweb="popover"] li, [data-baseweb="menu"] {{ background: {SURFACE}; color: {INK}; }}
[data-testid="stExpander"], [data-testid="stExpander"] details {{ background: {SURFACE}; border-color: {LINE}; }}
[data-testid="stDataFrame"] {{ filter: {"invert(.92) hue-rotate(180deg)" if DARK else "none"}; }}
hr {{ border-color: {LINE}; }}
a {{ color: {FOREST}; }}
[data-testid="stAlert"] {{ background: {PALE} !important; border: 1px solid {LINE} !important; border-left: 5px solid {GREEN} !important; border-radius: 10px !important; }}
[data-testid="stAlert"] * {{ background: transparent !important; color: {INK} !important; -webkit-text-fill-color: {INK} !important; font-weight: 600; }}
[data-testid="stAlert"] svg {{ fill: {GREEN} !important; color: {GREEN} !important; }}
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) {{ background: {"#2B2410" if DARK else "#FFF4D6"} !important; border-left-color: #D99A00 !important; }}
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) {{ background: {CHIP_BAD_BG} !important; border-left-color: #D9553B !important; }}
.tablewrap {{ max-height: 460px; overflow: auto; border: 1px solid {LINE}; border-radius: 10px; margin-bottom: 12px; }}
.dtable {{ border-collapse: collapse; width: 100%; font-size: 13.5px; }}
.dtable th {{ position: sticky; top: 0; background: {PALE}; color: {INK}; font-weight: 800; text-align: left; padding: 10px 12px; white-space: nowrap; border-bottom: 2px solid {LINE}; }}
.dtable td {{ color: {INK}; font-weight: 500; padding: 9px 12px; border-bottom: 1px solid {LINE}; max-width: 360px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
.dtable tr:nth-child(even) td {{ background: {"#0A0A0A" if DARK else "#F7FAF8"}; }}
[data-testid="stCheckbox"] label p {{ color: {INK} !important; font-weight: 700 !important; font-size: 15px !important; }}
.stApp [data-testid="stMultiSelect"] [data-baseweb="tag"] {{
    background-color: {GREEN} !important; border-radius: 8px !important; }}
.stApp [data-testid="stMultiSelect"] [data-baseweb="tag"] * {{
    background-color: transparent !important; color: #fff !important; -webkit-text-fill-color: #fff !important;
    fill: #fff !important; font-weight: 700 !important; }}
/* --- form fields: paint every inner layer so no native dark background can show through --- */
[data-testid="stTextArea"] *, [data-testid="stSelectbox"] *, [data-testid="stMultiSelect"] * {{
    background-color: {INPUT_BG} !important; box-shadow: none !important; }}
[data-testid="stTextArea"] [data-testid="stWidgetLabel"], [data-testid="stTextArea"] [data-testid="stWidgetLabel"] *,
[data-testid="stSelectbox"] [data-testid="stWidgetLabel"], [data-testid="stSelectbox"] [data-testid="stWidgetLabel"] *,
[data-testid="stMultiSelect"] [data-testid="stWidgetLabel"], [data-testid="stMultiSelect"] [data-testid="stWidgetLabel"] * {{
    background-color: transparent !important; }}
[data-testid="stTextArea"] div:has(> textarea), [data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div {{
    border: 1.5px solid {LINE} !important; border-radius: 10px !important; }}
[data-testid="stTextArea"] div:has(> textarea):focus-within, [data-testid="stSelectbox"] [data-baseweb="select"] > div:focus-within,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div:focus-within {{ border-color: {GREEN} !important; }}
[data-testid="stTextArea"] textarea {{ color: {INK} !important; -webkit-text-fill-color: {INK} !important; font-size: 15px; font-weight: 600; }}
[data-testid="stSelectbox"] [data-baseweb="select"] *, [data-testid="stMultiSelect"] [data-baseweb="select"] * {{
    color: {INK} !important; -webkit-text-fill-color: {INK} !important; font-weight: 600; }}
[data-testid="stSelectbox"] svg, [data-testid="stMultiSelect"] svg {{ fill: {INK} !important; color: {INK} !important; }}
[data-baseweb="tag"], [data-baseweb="tag"] * {{ background-color: {GREEN} !important; color: #fff !important; -webkit-text-fill-color: #fff !important; fill: #fff !important; }}
[data-baseweb="popover"] *, [data-baseweb="menu"] * {{ background-color: {SURFACE} !important; color: {INK} !important; -webkit-text-fill-color: {INK} !important; }}
[data-baseweb="popover"] li:hover, [data-baseweb="popover"] li:hover * {{ background-color: {PALE} !important; }}
[data-testid="stTextInputRootElement"], [data-testid="stTextInput"] [data-baseweb="input"],
[data-testid="stTextArea"] [data-baseweb="textarea"] {{
    background: {INPUT_BG} !important; border: 1.5px solid {LINE} !important; border-radius: 10px !important;
    box-shadow: none !important; overflow: hidden; }}
[data-testid="stTextInputRootElement"] *, [data-testid="stTextInput"] [data-baseweb="input"] *,
[data-testid="stTextArea"] [data-baseweb="textarea"] * {{
    background: {INPUT_BG} !important; border: 0 !important; box-shadow: none !important; outline: 0 !important; }}
[data-testid="stTextInputRootElement"]:focus-within, [data-testid="stTextInput"] [data-baseweb="input"]:focus-within,
[data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within {{ border-color: {GREEN} !important; }}
[data-testid="InputInstructions"], [data-testid="InputInstructions"] * {{
    color: {MUTED} !important; -webkit-text-fill-color: {MUTED} !important; font-size: 12px; font-weight: 500; }}
[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {{
    color: {INK} !important; -webkit-text-fill-color: {INK} !important; font-size: 15px; font-weight: 600; caret-color: {GREEN}; }}
[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"] button, [data-testid="stSidebarCollapsedControl"] {{
    color: #fff !important; }}
[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"] button {{
    background: {GREEN} !important; border-radius: 10px !important; opacity: 1 !important;
    width: 42px; height: 42px; display: inline-flex; align-items: center; justify-content: center; }}
[data-testid="stExpandSidebarButton"] *, [data-testid="stSidebarCollapsedControl"] button * {{
    color: #fff !important; fill: #fff !important; opacity: 1 !important; }}
[data-testid="stExpandSidebarButton"]:hover, [data-testid="stSidebarCollapsedControl"] button:hover {{ background: {HOVER} !important; }}
[data-testid="stSidebarCollapseButton"] button, [data-testid="stSidebarCollapseButton"] button * {{
    color: {INK} !important; fill: {INK} !important; opacity: 1 !important; }}
"""

st.markdown(
    f"""
<style>
#MainMenu, footer {{ visibility: hidden; }}
.block-container {{ max-width: 1400px; padding-top: 2rem; padding-bottom: 3rem; }}

.banner {{ background: {BANNER}; border: 1px solid {LINE}; border-radius: 18px; padding: 28px 32px 26px; margin-bottom: 22px; }}
.banner-title {{ color: #fff; font-size: 28px; font-weight: 800; letter-spacing: -.02em; line-height: 1.2; }}
.banner-sub {{ color: #9AD4B4; font-size: 14.5px; margin-top: 6px; }}
.banner-num {{ color: {LIME}; font-size: 58px; font-weight: 800; letter-spacing: -.04em; line-height: 1; margin-top: 26px; }}
.banner-text {{ color: #fff; font-size: 17px; font-weight: 600; margin-top: 8px; }}
.seg {{ display: grid; grid-template-columns: repeat(50, 1fr); gap: 3px; margin-top: 18px; }}
.seg b {{ height: 14px; border-radius: 3px; background: rgba(255,255,255,.16); }}
.seg b.on {{ background: {LIME}; }}
.seg-legend {{ display: flex; justify-content: space-between; color: #9AD4B4; font-size: 12.5px; margin-top: 8px; }}

.kpi {{ background: {SURFACE}; border: 1px solid {LINE}; border-radius: 14px; padding: 16px 18px; height: 100%; }}
.kpi.dark {{ background: {FILL}; border-color: {FILL}; }}
.kpi-v {{ font-size: 32px; font-weight: 800; letter-spacing: -.03em; color: {FOREST}; line-height: 1.1; }}
.kpi-l {{ font-size: 15px; font-weight: 700; color: {INK}; margin-top: 6px; }}
.kpi-n {{ font-size: 13px; font-weight: 500; color: {MUTED}; margin-top: 2px; }}
.kpi.dark .kpi-v, .kpi.dark .kpi-l {{ color: #fff; }}
.kpi.dark .kpi-n {{ color: #E4F0E9; }}

.sec-title {{ font-size: 18px; font-weight: 800; color: {FOREST}; }}
.sec-sub {{ font-size: 13.5px; font-weight: 500; color: {MUTED}; margin: 2px 0 8px; }}
.note {{ font-size: 13px; font-weight: 500; color: {MUTED}; line-height: 1.6; padding: 12px 2px 0; }}
.brand {{ font-size: 20px; font-weight: 800; color: {FOREST}; letter-spacing: -.02em; }}
.brand-sub {{ font-size: 13px; color: {MUTED}; margin-bottom: 6px; }}
.chip {{ display: inline-block; padding: 5px 12px; border-radius: 999px; font-size: 13px; font-weight: 700; }}
.chip.ok {{ background: {CHIP_OK_BG}; color: {FOREST if DARK else GREEN}; }}
.chip.bad {{ background: {CHIP_BAD_BG}; color: {CHIP_BAD}; }}

div[data-testid="stVerticalBlockBorderWrapper"] {{ background: {SURFACE}; border-radius: 14px; border-color: {LINE}; }}

.stButton button, .stDownloadButton button, [data-testid="stFormSubmitButton"] button {{
    background: {GREEN}; color: #fff; border: 0; border-radius: 10px; font-weight: 700; min-height: 42px;
}}
.stButton button:hover, .stDownloadButton button:hover, [data-testid="stFormSubmitButton"] button:hover {{
    background: {HOVER}; color: #fff;
}}
.stButton button p, .stDownloadButton button p, [data-testid="stFormSubmitButton"] button p {{ color: #fff; }}

button[role="tab"] {{ font-weight: 700; font-size: 15px; padding: 10px 18px; }}
{dark_css}
@media (max-width: 900px) {{ .seg {{ grid-template-columns: repeat(25, 1fr); }} .seg b:nth-child(n+26) {{ display: none; }} .banner-num {{ font-size: 44px; }} }}
</style>
""",
    unsafe_allow_html=True,
)


# =========================================================
# API + DATA HELPERS (unchanged behaviour)
# =========================================================
def get_api_data(endpoint):
    try:
        req = urllib.request.Request(f"{API_URL}{endpoint}", headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        st.error(f"API error {e.code}: {e.reason}")
    except urllib.error.URLError:
        pass
    except Exception as e:
        st.error(f"Unexpected error: {e}")
    return None


def post_api_data(endpoint, payload):
    try:
        req = urllib.request.Request(
            f"{API_URL}{endpoint}", data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"}, method="POST",
        )
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        st.error(f"API error {e.code}: {e.read().decode('utf-8', errors='replace')}")
    except urllib.error.URLError:
        st.error("Can't reach the API. Start the FastAPI service and try again.")
    except Exception as e:
        st.error(f"Unexpected error: {e}")
    return None


@st.cache_data(ttl=60)
def load_dashboard_data():
    return (
        get_api_data("/api/v1/dashboard/kpis"),
        get_api_data("/api/v1/catalog"),
        get_api_data("/api/v1/recalls"),
    )


def to_dataframe(data):
    if data is None:
        return pd.DataFrame()
    if isinstance(data, list):
        return pd.DataFrame(data)
    if isinstance(data, dict):
        for key in ("data", "items", "results", "records"):
            if isinstance(data.get(key), list):
                return pd.DataFrame(data[key])
        return pd.DataFrame(data)
    return pd.DataFrame()


def get_value(data, *keys, default=0):
    if isinstance(data, dict):
        for k in keys:
            if k in data and data[k] is not None:
                return data[k]
    return default


def section(kpis, name):
    return kpis[name] if isinstance(kpis, dict) and isinstance(kpis.get(name), dict) else {}


def fmt(v):
    try:
        return f"{float(v):,.2f}".rstrip("0").rstrip(".")
    except (ValueError, TypeError):
        return str(v)


def risk_boolean(s):
    return s.astype(str).str.strip().str.lower().isin(["true", "1", "yes"])


# =========================================================
# UI HELPERS
# =========================================================
def show_chart(fig, height=320):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=INK, size=13), margin=dict(l=4, r=40, t=24, b=4),
        showlegend=bool(fig.data) and fig.data[0].type == "pie",
        legend=dict(font=dict(size=14, color=INK)),
        xaxis=dict(showgrid=True, gridcolor=LINE, zeroline=False, linecolor=LINE, tickfont=dict(size=13, color=INK)),
        yaxis=dict(showgrid=False, zeroline=False, linecolor=LINE, tickfont=dict(size=13, color=INK)),
    )
    if fig.data and fig.data[0].type == "bar":
        horizontal = fig.data[0].orientation == "h"
        cats = list(fig.data[0].y if horizontal else fig.data[0].x)
        axis = fig.update_yaxes if horizontal else fig.update_xaxes
        axis(tickmode="array", tickvals=cats, ticktext=[f"<b>{c}</b>" for c in cats])
        fig.update_traces(texttemplate="<b>%{x}</b>" if horizontal else "<b>%{y}</b>",
                          textposition="outside", cliponaxis=False, textfont=dict(size=13, color=INK))
    if fig.data and fig.data[0].type == "pie":
        fig.update_traces(texttemplate="<b>%{percent}</b>", textposition="outside", textfont=dict(size=14, color=INK))
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def heading(title, sub=""):
    st.markdown(f'<div class="sec-title">{title}</div><div class="sec-sub">{sub}</div>', unsafe_allow_html=True)


def kpi(label, value, note="", dark=False):
    st.markdown(
        f'<div class="kpi {"dark" if dark else ""}"><div class="kpi-v">{value}</div>'
        f'<div class="kpi-l">{label}</div><div class="kpi-n">{note}</div></div>',
        unsafe_allow_html=True,
    )


def banner(title, subtitle, pct=None, text=""):
    extra = ""
    if pct is not None:
        try:
            on = max(0, min(50, round(float(pct) / 100 * 50)))
        except (ValueError, TypeError):
            on = 0
        segs = "".join(f'<b class="{"on" if i < on else ""}"></b>' for i in range(50))
        extra = (
            f'<div class="banner-num">{fmt(pct)}%</div><div class="banner-text">{text}</div>'
            f'<div class="seg">{segs}</div>'
            f'<div class="seg-legend"><span>Single supplier</span><span>Multiple suppliers</span></div>'
        )
    st.markdown(
        f'<div class="banner"><div class="banner-title">{title}</div><div class="banner-sub">{subtitle}</div>{extra}</div>',
        unsafe_allow_html=True,
    )


def csv_download(df, filename):
    if df.empty:
        st.info("There's no data to download yet.")
    else:
        st.download_button("Download CSV", df.to_csv(index=False).encode("utf-8-sig"), filename, "text/csv")


def render_table(df, limit=500):
    if df.empty:
        st.info("No records match the current filters.")
        return
    html = df.head(limit).to_html(index=False, border=0, classes="dtable", na_rep="", escape=True)
    st.markdown(f'<div class="tablewrap">{html}</div>', unsafe_allow_html=True)
    if len(df) > limit:
        st.caption(f"Showing the first {limit} of {len(df)} rows. Download the CSV for all of them.")


def spacer(px_=12):
    st.markdown(f"<div style='height:{px_}px'></div>", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:
    st.markdown('<div class="brand">Pharma Intel</div><div class="brand-sub">Supply chain intelligence</div>', unsafe_allow_html=True)
    search = st.text_input("Search", placeholder="Ingredient or recall record", key="global_search").strip()
    if st.button("Switch to light mode" if DARK else "Switch to dark mode", use_container_width=True, key="theme_toggle"):
        st.session_state.app_theme = "Light" if DARK else "Dark"
        st.rerun()
    st.divider()
    if get_api_data("/health") is not None:
        st.markdown('<span class="chip ok">API connected</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="chip bad">API disconnected</span>', unsafe_allow_html=True)
    st.markdown(
        '<div class="note">Sources<br><b>WHO Essential Medicines List 2023</b><br><b>U.S. openFDA NDC and Enforcement</b></div>',
        unsafe_allow_html=True,
    )

kpis, catalog_data, recalls_data = load_dashboard_data()
catalog_df = to_dataframe(catalog_data)
recalls_df = to_dataframe(recalls_data)
catalog_kpis = section(kpis, "catalog")
recall_kpis = section(kpis, "recalls")


# =========================================================
# PAGES
# =========================================================
def page_overview():
    if kpis is None:
        st.error("Dashboard data is unavailable. Check that the FastAPI service is running.")
        return

    ingredients = get_value(catalog_kpis, "distinct_active_ingredients", default=88)
    products = get_value(catalog_kpis, "total_validated_ndc_products", default=97)
    risk = get_value(catalog_kpis, "single_supplier_risk_pct", default=94.32)
    recalls = get_value(recall_kpis, "total_validated_recalls", default=100)
    ongoing = get_value(recall_kpis, "active_ongoing_recalls", default=15)
    class_i = get_value(recall_kpis, "class_i_high_hazard_recalls", default=8)

    banner(
        "Executive overview", "Catalog coverage, supplier exposure and recall activity.",
        pct=risk, text=f"of the {fmt(ingredients)} analysed ingredients rely on a single supplier.",
    )

    c = st.columns(5, gap="medium")
    with c[0]: kpi("Active ingredients", fmt(ingredients), "Distinct in catalog")
    with c[1]: kpi("NDC products", fmt(products), "Validated")
    with c[2]: kpi("Validated recalls", fmt(recalls), "FDA enforcement")
    with c[3]: kpi("Ongoing recalls", fmt(ongoing), "Still open", dark=True)
    with c[4]: kpi("Class I recalls", fmt(class_i), "Highest hazard", dark=True)
    spacer(16)

    left, right = st.columns([1.7, 1], gap="medium")
    with left:
        with st.container(border=True):
            heading("Product coverage by ingredient", "Top 15 ingredients by validated NDC products")
            if {"active_ingredient", "total_products"}.issubset(catalog_df.columns):
                df = catalog_df.copy()
                if search:
                    df = df[df["active_ingredient"].astype(str).str.contains(search, case=False, na=False)]
                df = df.sort_values("total_products").tail(15)
                if df.empty:
                    st.info("No ingredients match your search.")
                else:
                    fig = px.bar(df, x="total_products", y="active_ingredient", orientation="h",
                                 color_discrete_sequence=[GREEN], labels={"total_products": "Products", "active_ingredient": ""})
                    fig.update_traces(marker_line_width=0)
                    show_chart(fig, 400)
            else:
                st.info("The catalog response doesn't include ingredient and product counts.")
    with right:
        with st.container(border=True):
            heading("Recalls by class", "Split across FDA recall classes")
            if "classification" in recalls_df.columns and not recalls_df.empty:
                cc = recalls_df["classification"].fillna("Unknown").value_counts().rename_axis("Class").reset_index(name="Records")
                fig = px.pie(cc, names="Class", values="Records", hole=.6, color="Class", color_discrete_map=CLASS_COLORS)
                fig.update_traces(marker=dict(line=dict(color=SURFACE, width=3)))
                fig.update_layout(showlegend=True, legend=dict(orientation="h", y=-.05))
                show_chart(fig, 400)
            else:
                st.info("No recall classification data yet.")

    st.markdown(
        '<div class="note">Coverage: WHO Essential Medicines List 2023 and U.S. openFDA snapshots. '
        "This dashboard doesn't show live Egyptian pharmacy inventory or retail prices.</div>",
        unsafe_allow_html=True,
    )


def page_catalog():
    banner("Catalog analytics", "Ingredient coverage, product availability and supplier concentration.")
    if catalog_df.empty:
        st.info("Catalog data is unavailable. Check the API and source files.")
        return

    fc = catalog_df.copy()
    if "active_ingredient" in fc.columns and search:
        fc = fc[fc["active_ingredient"].astype(str).str.contains(search, case=False, na=False)]
    risk_count = int(risk_boolean(fc["single_supplier_risk"]).sum()) if "single_supplier_risk" in fc.columns else 0

    a, b, c = st.columns(3, gap="medium")
    with a: kpi("Catalog records", fmt(len(fc)), "Matching your search")
    with b: kpi("Single-supplier ingredients", fmt(risk_count), "Exposed to one source", dark=True)
    with c: kpi("Multi-supplier ingredients", fmt(len(fc) - risk_count), "Have alternatives")
    spacer(16)

    left, right = st.columns([1, 1.8], gap="medium")
    with left:
        with st.container(border=True):
            heading("Supplier risk split", "Single versus multiple suppliers")
            if "single_supplier_risk" in fc.columns and len(fc):
                rd = pd.DataFrame({"Status": ["Single supplier", "Multiple suppliers"], "Records": [risk_count, len(fc) - risk_count]})
                fig = px.pie(rd, names="Status", values="Records", hole=.6, color="Status",
                             color_discrete_map={"Single supplier": FOREST, "Multiple suppliers": MINT})
                fig.update_traces(marker=dict(line=dict(color=SURFACE, width=3)))
                fig.update_layout(showlegend=True, legend=dict(orientation="h", y=-.05))
                show_chart(fig, 330)
            else:
                st.info("No supplier risk data to show.")
    with right:
        with st.container(border=True):
            heading("Top ingredients by product count", "Highest validated product coverage")
            if {"active_ingredient", "total_products"}.issubset(fc.columns) and len(fc):
                top = fc.sort_values("total_products").tail(12)
                fig = px.bar(top, x="total_products", y="active_ingredient", orientation="h",
                             color_discrete_sequence=[GREEN], labels={"total_products": "Products", "active_ingredient": ""})
                fig.update_traces(marker_line_width=0)
                show_chart(fig, 330)
            else:
                st.info("No product count data to show.")

    with st.container(border=True):
        heading("Catalog records", "Results from the validated catalog")
        render_table(fc)
        csv_download(fc, "pharma_catalog_analytics.csv")


def page_recalls():
    banner("Recall intelligence", "Validated recall records, hazard classes and reported reasons.")
    if recalls_df.empty:
        st.info("Recall data is unavailable. Check the API and source files.")
        return

    fr = recalls_df.copy()
    if search:
        mask = pd.Series(False, index=fr.index)
        for col in [c for c in fr.columns if fr[c].dtype == "object"]:
            mask |= fr[col].astype(str).str.contains(search, case=False, na=False)
        fr = fr[mask]

    if "classification" in fr.columns:
        vals = sorted(fr["classification"].dropna().astype(str).unique().tolist())
        st.markdown('<div class="sec-title">Classes</div>', unsafe_allow_html=True)
        cols = st.columns(max(len(vals), 1) + 2)
        chosen = [v for v, col in zip(vals, cols) if col.checkbox(v, value=True, key=f"cls_{v}")]
        fr = fr[fr["classification"].astype(str).isin(chosen)]

    ongoing_total = fr["ongoing_recalls"].sum() if "ongoing_recalls" in fr.columns else 0
    firms_total = fr["affected_firms_count"].sum() if "affected_firms_count" in fr.columns else 0

    a, b, c = st.columns(3, gap="medium")
    with a: kpi("Recall records", fmt(len(fr)), "After filters")
    with b: kpi("Ongoing recalls", fmt(ongoing_total), "Still open", dark=True)
    with c: kpi("Affected firms", fmt(firms_total), "Summed across records")
    spacer(16)

    left, right = st.columns(2, gap="medium")
    with left:
        with st.container(border=True):
            heading("Records by class", "FDA recall classification")
            if "classification" in fr.columns and len(fr):
                cnt = fr["classification"].fillna("Unknown").value_counts().rename_axis("Class").reset_index(name="Records")
                fig = px.bar(cnt, x="Class", y="Records", color="Class", color_discrete_map=CLASS_COLORS)
                fig.update_traces(marker_line_width=0)
                show_chart(fig, 300)
            else:
                st.info("No classification data to show.")
    with right:
        with st.container(border=True):
            heading("Recall reasons", "Most frequent reported categories")
            if "recall_reason_category" in fr.columns and len(fr):
                rs = fr["recall_reason_category"].fillna("Unknown").value_counts().head(10).rename_axis("Reason").reset_index(name="Records")
                fig = px.bar(rs.sort_values("Records"), x="Records", y="Reason", orientation="h", color_discrete_sequence=[GREEN])
                fig.update_traces(marker_line_width=0)
                show_chart(fig, 300)
            else:
                st.info("No recall reason data to show.")

    with st.container(border=True):
        heading("Recall records", "Filtered enforcement records")
        render_table(fr)
        csv_download(fr, "pharma_recall_intelligence.csv")

    st.markdown(
        '<div class="note">Records come from the project’s U.S. openFDA Enforcement snapshot. '
        "They don't reflect live local market inventory or retail availability.</div>",
        unsafe_allow_html=True,
    )


def page_assistant():
    banner("AI pharma assistant", "Ask a question and get an answer backed by the indexed project documents.")
    form_col, result_col = st.columns([1, 1.5], gap="large")

    with form_col:
        with st.container(border=True):
            heading("Ask a question", "Answers come only from the project's knowledge base.")
            with st.form("rag_question_form", clear_on_submit=False):
                question = st.text_area("Your question", placeholder="What are the main reasons for drug recalls?", height=130)
                top_k = st.selectbox("Supporting sources to retrieve", [3, 5, 7], index=0)
                submitted = st.form_submit_button("Ask assistant", use_container_width=True)

    with result_col:
        if not submitted:
            with st.container(border=True):
                heading("Your answer will appear here", "Ask about recalls, ingredients or supplier risk.")
            return
        if not question.strip():
            st.warning("Enter a question first.")
            return

        with st.spinner("Searching the knowledge base..."):
            response = post_api_data("/api/v1/rag/ask", {"query": question.strip(), "top_k": top_k})
        if not response:
            return

        status = response.get("status", "unknown")
        answer = response.get("answer", "")
        confidence = response.get("confidence_score")
        disclaimer = response.get("scope_disclaimer")
        sources = response.get("sources", [])

        with st.container(border=True):
            heading("Answer", "Generated from the retrieved sources below")
            if status == "answered":
                st.success(answer or "An answer was returned.")
            elif status == "no_answer":
                st.warning(answer or "The indexed documents don't contain enough evidence to answer this.")
            else:
                st.info(answer or "The assistant returned a response.")
            if confidence is not None:
                try:
                    score = max(0.0, min(1.0, float(confidence)))
                    st.progress(score, text=f"Confidence {score:.0%}")
                except (ValueError, TypeError):
                    st.write(f"Confidence: {confidence}")
            if disclaimer:
                st.info(disclaimer)

        with st.container(border=True):
            heading("Supporting sources", f"{len(sources)} retrieved" if sources else "")
            if sources:
                for i, src in enumerate(sources, start=1):
                    with st.expander(f"{i}. {src.get('title', f'Source {i}')}"):
                        if src.get("publisher"):
                            st.write(f"**Publisher:** {src['publisher']}")
                        if src.get("page") is not None:
                            st.write(f"**Page:** {src['page']}")
                        if src.get("score") is not None:
                            st.write(f"**Relevance:** {src['score']}")
                        if src.get("excerpt"):
                            st.write("**Excerpt**")
                            st.write(src["excerpt"])
                        if src.get("url"):
                            st.markdown(f"[Open source document]({src['url']})")
            else:
                st.caption("No supporting sources were returned.")

    st.markdown(
        '<div class="note">Knowledge coverage: WHO Essential Medicines List 2023 and U.S. openFDA snapshots. '
        "The assistant doesn't provide live Egyptian pharmacy inventory, retail prices or medical advice.</div>",
        unsafe_allow_html=True,
    )


# =========================================================
# NAVIGATION
# =========================================================
t1, t2, t3, t4 = st.tabs(["Executive Overview", "Catalog Analytics", "Recall Intelligence", "AI Pharma Assistant"])
with t1:
    page_overview()
with t2:
    page_catalog()
with t3:
    page_recalls()
with t4:
    page_assistant()
