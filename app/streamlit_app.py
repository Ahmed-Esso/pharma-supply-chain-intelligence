import base64
import json
from pathlib import Path
import urllib.error
import urllib.request

import pandas as pd
import plotly.express as px
import streamlit as st

API_URL = "http://127.0.0.1:8000"
APP_DIR = Path(__file__).resolve().parent
LOGO_PATH = APP_DIR / "assets" / "project_logo.png"

st.set_page_config(
    page_title="Pharma Supply Chain Intelligence",
    page_icon=str(LOGO_PATH) if LOGO_PATH.exists() else "💊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =========================================================
# THEME (Original Green & White Light Theme — No Dark Mode, No Sidebar)
# =========================================================
PAGE, SURFACE = "#FFFFFF", "#FFFFFF"
BANNER, FOREST, GREEN, LEAF, MINT = "#0B3D2E", "#0B3D2E", "#1B7F5C", "#4FB286", "#9AD4B4"
PALE, LINE, INK, MUTED, LIME = "#E4F0E9", "#BFD5C8", "#0A1A13", "#35503F", "#C6F26B"
HOVER, FILL, INPUT_BG = "#0B3D2E", "#1B7F5C", "#F1F6F3"
CHIP_OK_BG, CHIP_BAD_BG, CHIP_BAD = "#E4F0E9", "#FBE9E4", "#B4432A"

SEQ = [FOREST, GREEN, LEAF, MINT]
CLASS_COLORS = {"Class I": FOREST, "Class II": GREEN, "Class III": MINT, "Unknown": "#7C9288"}

LOGO_B64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii") if LOGO_PATH.exists() else ""

st.markdown(
    f"""
<style>
:root {{ color-scheme: light; }}
#MainMenu, footer, header[data-testid="stHeader"] {{ display: none !important; }}
[data-testid="stSidebar"], [data-testid="stSidebarNav"], [data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"], [data-testid="stExpandSidebarButton"] {{ display: none !important; }}

html, body, .stApp, [data-testid="stMain"], .main, [data-testid="stAppViewContainer"] {{ background: {PAGE}; }}

/* Full wide width — never squeezed in the center */
.block-container, [data-testid="stMainBlockContainer"] {{
    max-width: 100% !important;
    width: 100% !important;
    padding: 1rem 2rem 2.5rem 2rem !important;
}}

/* Top bar with project logo, title, search & API status */
.topbar-brand {{ display: flex; align-items: center; gap: 15px; }}
.topbar-logo {{ width: 64px; height: 64px; object-fit: contain; flex-shrink: 0; }}
.brand {{ font-size: 23px; font-weight: 800; color: {FOREST}; letter-spacing: -.02em; line-height: 1.15; }}
.brand-sub {{ font-size: 13.5px; color: {MUTED}; margin-top: 3px; }}
.status-wrap {{ display: flex; justify-content: flex-end; align-items: center; height: 48px; }}
.ans-box {{ background: {PALE}; border: 1px solid {LINE}; border-left: 5px solid {GREEN}; border-radius: 10px; padding: 14px 18px; margin-bottom: 12px; color: {INK}; line-height: 1.6; }}
.ans-box.warn {{ background: #FFF4D6; border-left-color: #D99A00; }}
.engine-badge {{ display: inline-flex; align-items: center; gap: 6px; padding: 4px 12px; border-radius: 999px; font-size: 12.5px; font-weight: 700; margin-bottom: 10px; border: 1px solid {LINE}; }}
.engine-badge.gemini {{ background: #E4F0E9; color: {FOREST}; border-color: {GREEN}; }}
.engine-badge.extractive {{ background: #F1F6F3; color: {MUTED}; border-color: {LINE}; }}
.engine-badge.guardrail {{ background: #FFF4D6; color: #8A5A00; border-color: #E2B94B; }}
.q-hint {{ font-size: 12.5px; font-weight: 700; color: {MUTED}; margin: 12px 0 6px; text-transform: uppercase; letter-spacing: .04em; }}
.chip {{ display: inline-flex; align-items: center; gap: 6px; padding: 6px 13px; border-radius: 999px; font-size: 13px; font-weight: 700; white-space: nowrap; }}
.chip.ok {{ background: {CHIP_OK_BG}; color: {GREEN}; }}
.chip.bad {{ background: {CHIP_BAD_BG}; color: {CHIP_BAD}; }}
.chip-dot {{ width: 7px; height: 7px; border-radius: 50%; display: inline-block; }}
.chip.ok .chip-dot {{ background: {GREEN}; }}
.chip.bad .chip-dot {{ background: {CHIP_BAD}; }}
.topbar-sep {{ height: 1px; background: {PALE}; margin: 10px 0 8px; }}

/* Sleeker executive banner in the exact green theme */
.banner {{ background: {BANNER}; border: 1px solid {LINE}; border-radius: 12px; padding: 20px 26px 18px; margin-bottom: 18px; }}
.banner-top {{ display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 12px; }}
.banner-title {{ color: #fff; font-size: 24px; font-weight: 800; letter-spacing: -.02em; line-height: 1.2; }}
.banner-sub {{ color: {MINT}; font-size: 14px; margin-top: 4px; }}
.banner-metric {{ display: flex; align-items: baseline; gap: 14px; margin-top: 14px; flex-wrap: wrap; }}
.banner-num {{ color: {LIME}; font-size: 40px; font-weight: 800; letter-spacing: -.03em; line-height: 1; }}
.banner-text {{ color: #fff; font-size: 15.5px; font-weight: 600; }}
.bar-track {{ width: 100%; height: 8px; border-radius: 999px; background: rgba(255,255,255,.16); margin-top: 12px; overflow: hidden; }}
.bar-fill {{ height: 100%; border-radius: 999px; background: {LIME}; }}
.seg-legend {{ display: flex; justify-content: space-between; color: {MINT}; font-size: 12px; margin-top: 6px; }}

/* KPI cards */
.kpi {{ background: {SURFACE}; border: 1px solid {LINE}; border-radius: 10px; padding: 15px 18px; height: 100%; }}
.kpi.dark {{ background: {FILL}; border-color: {FILL}; }}
.kpi-v {{ font-size: 30px; font-weight: 800; letter-spacing: -.03em; color: {FOREST}; line-height: 1.1; }}
.kpi-l {{ font-size: 14.5px; font-weight: 700; color: {INK}; margin-top: 6px; }}
.kpi-n {{ font-size: 12.5px; font-weight: 500; color: {MUTED}; margin-top: 2px; }}
.kpi.dark .kpi-v, .kpi.dark .kpi-l {{ color: #fff; }}
.kpi.dark .kpi-n {{ color: {PALE}; }}

.sec-title {{ font-size: 17px; font-weight: 800; color: {FOREST}; }}
.sec-sub {{ font-size: 13px; font-weight: 500; color: {MUTED}; margin: 2px 0 8px; }}
.note {{ font-size: 13px; font-weight: 500; color: {MUTED}; line-height: 1.6; padding: 12px 2px 0; }}

div[data-testid="stVerticalBlockBorderWrapper"] {{ background: {SURFACE}; border-radius: 10px; border-color: {LINE}; }}

/* Typography & controls */
[data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li,
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p, [data-testid="stProgress"] p,
[data-testid="stSpinner"] p, [data-testid="stExpander"] summary p {{ color: {INK}; }}
[data-testid="stCaptionContainer"] {{ color: {MUTED}; }}
button[role="tab"] {{ font-weight: 700; font-size: 15px; padding: 10px 18px; }}
button[role="tab"] p {{ color: {MUTED}; }}
button[role="tab"][aria-selected="true"] p {{ color: {FOREST}; }}
hr {{ border-color: {LINE}; }}
a {{ color: {FOREST}; }}

[data-testid="stTextInputRootElement"], [data-testid="stTextInput"] [data-baseweb="input"],
[data-testid="stTextArea"] [data-baseweb="textarea"],
[data-testid="stSelectbox"] [data-baseweb="select"] > div {{
    background: {INPUT_BG} !important; border: 1.5px solid {LINE} !important; border-radius: 10px !important;
    box-shadow: none !important;
}}
[data-testid="stTextInputRootElement"] *, [data-testid="stTextInput"] [data-baseweb="input"] *,
[data-testid="stTextArea"] [data-baseweb="textarea"] * {{
    background: {INPUT_BG} !important; border: 0 !important; box-shadow: none !important; outline: 0 !important;
}}
[data-testid="stTextInputRootElement"]:focus-within, [data-testid="stTextInput"] [data-baseweb="input"]:focus-within,
[data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within,
[data-testid="stSelectbox"] [data-baseweb="select"] > div:focus-within {{ border-color: {GREEN} !important; }}
[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {{
    color: {INK} !important; -webkit-text-fill-color: {INK} !important; font-size: 14.5px; font-weight: 600; caret-color: {GREEN};
}}
input::placeholder, textarea::placeholder {{ color: {MUTED} !important; -webkit-text-fill-color: {MUTED} !important; opacity: 0.85 !important; }}
[data-testid="stSelectbox"] [data-baseweb="select"] * {{ color: {INK} !important; -webkit-text-fill-color: {INK} !important; font-weight: 600; }}
[data-testid="stCheckbox"] label p {{ color: {INK} !important; font-weight: 700 !important; font-size: 14.5px !important; }}

[data-testid="stAlert"] {{ background: {PALE} !important; border: 1px solid {LINE} !important; border-left: 5px solid {GREEN} !important; border-radius: 10px !important; }}
[data-testid="stAlert"] * {{ background: transparent !important; color: {INK} !important; -webkit-text-fill-color: {INK} !important; font-weight: 600; }}
[data-testid="stAlert"] svg {{ fill: {GREEN} !important; color: {GREEN} !important; }}
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) {{ background: #FFF4D6 !important; border-left-color: #D99A00 !important; }}
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) {{ background: {CHIP_BAD_BG} !important; border-left-color: #D9553B !important; }}

.stButton button, .stDownloadButton button, [data-testid="stFormSubmitButton"] button {{
    background: {GREEN}; color: #fff; border: 0; border-radius: 10px; font-weight: 700; min-height: 40px;
}}
.stButton button:hover, .stDownloadButton button:hover, [data-testid="stFormSubmitButton"] button:hover {{
    background: {HOVER}; color: #fff;
}}
.stButton button p, .stDownloadButton button p, [data-testid="stFormSubmitButton"] button p {{ color: #fff; }}

.tablewrap {{ max-height: 460px; overflow: auto; border: 1px solid {LINE}; border-radius: 10px; margin-bottom: 12px; }}
.dtable {{ border-collapse: collapse; width: 100%; font-size: 13.5px; }}
.dtable th {{ position: sticky; top: 0; background: {PALE}; color: {INK}; font-weight: 800; text-align: left; padding: 10px 12px; white-space: nowrap; border-bottom: 2px solid {LINE}; }}
.dtable td {{ color: {INK}; font-weight: 500; padding: 9px 12px; border-bottom: 1px solid {LINE}; max-width: 360px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
.dtable tr:nth-child(even) td {{ background: #F7FAF8; }}
</style>
""",
    unsafe_allow_html=True,
)


# =========================================================
# API + DATA HELPERS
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
            f"{API_URL}{endpoint}",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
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
def show_chart(fig, height=340):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=INK, size=13),
        margin=dict(l=4, r=40, t=20, b=4),
        showlegend=bool(fig.data) and fig.data[0].type == "pie",
        legend=dict(font=dict(size=13.5, color=INK)),
        xaxis=dict(showgrid=True, gridcolor=LINE, zeroline=False, linecolor=LINE, tickfont=dict(size=12.5, color=INK)),
        yaxis=dict(showgrid=False, zeroline=False, linecolor=LINE, tickfont=dict(size=12.5, color=INK)),
    )
    if fig.data and fig.data[0].type == "bar":
        horizontal = fig.data[0].orientation == "h"
        cats = list(dict.fromkeys(v for tr in fig.data for v in (tr.y if horizontal else tr.x)))
        axis = fig.update_yaxes if horizontal else fig.update_xaxes
        axis(tickmode="array", tickvals=cats, ticktext=[f"<b>{c}</b>" for c in cats])
        fig.update_traces(
            texttemplate="<b>%{x}</b>" if horizontal else "<b>%{y}</b>",
            textposition="outside",
            cliponaxis=False,
            textfont=dict(size=13, color=INK),
        )
    if fig.data and fig.data[0].type == "pie":
        fig.update_traces(texttemplate="<b>%{percent}</b>", textposition="outside", textfont=dict(size=13.5, color=INK))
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
            width_pct = max(0.0, min(100.0, float(pct)))
        except (ValueError, TypeError):
            width_pct = 0.0
        extra = (
            f'<div class="banner-metric"><span class="banner-num">{fmt(pct)}%</span>'
            f'<span class="banner-text">{text}</span></div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{width_pct:.2f}%"></div></div>'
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
# TOP HEADER BAR (Logo + Title + Search + API Status — No Sidebar)
# =========================================================
api_ok = get_api_data("/health") is not None

h_brand, h_search, h_status = st.columns([5.6, 3.2, 1.2], vertical_alignment="center")
with h_brand:
    logo_html = (
        f'<img class="topbar-logo" src="data:image/png;base64,{LOGO_B64}" alt="Pharma Intel Logo" />'
        if LOGO_B64
        else ""
    )
    st.markdown(
        f'<div class="topbar-brand">{logo_html}'
        f'<div><div class="brand">Pharma Supply Chain Intelligence</div>'
        f'<div class="brand-sub">WHO Essential Medicines List 2023 &middot; U.S. openFDA NDC &amp; Enforcement</div>'
        f"</div></div>",
        unsafe_allow_html=True,
    )

with h_search:
    search = st.text_input(
        "Search",
        placeholder="Search ingredient, recall class, or reason...",
        key="global_search",
        label_visibility="collapsed",
    ).strip()

with h_status:
    if api_ok:
        st.markdown(
            '<div class="status-wrap"><span class="chip ok"><span class="chip-dot"></span>API connected</span></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="status-wrap"><span class="chip bad"><span class="chip-dot"></span>API disconnected</span></div>',
            unsafe_allow_html=True,
        )

st.markdown('<div class="topbar-sep"></div>', unsafe_allow_html=True)

kpis, catalog_data, recalls_data = load_dashboard_data()
catalog_df = to_dataframe(catalog_data)
recalls_df = to_dataframe(recalls_data)
catalog_kpis = section(kpis, "catalog_kpis") or section(kpis, "catalog")
recall_kpis = section(kpis, "recall_kpis") or section(kpis, "recalls")


# =========================================================
# PAGES
# =========================================================
def page_overview():
    if kpis is None:
        st.error("Dashboard data is unavailable. Check that the FastAPI service is running.")
        return

    ingredients = get_value(catalog_kpis, "distinct_active_ingredients", default=88)
    who_matched = get_value(catalog_kpis, "who_essential_matched_ingredients", default=35)
    products = get_value(catalog_kpis, "total_validated_ndc_products", default=97)
    risk = get_value(catalog_kpis, "single_supplier_risk_pct", default=94.32)
    recalls = get_value(recall_kpis, "total_validated_recalls", default=100)
    firms = get_value(recall_kpis, "distinct_recalling_firms", default=79)
    ongoing = get_value(recall_kpis, "active_ongoing_recalls", default=15)
    class_i = get_value(recall_kpis, "class_i_high_hazard_recalls", default=8)
    quarantined = kpis.get("quarantine_records_count", 3) if isinstance(kpis, dict) else 3

    banner(
        "Executive overview",
        "Catalog coverage, supplier exposure and recall activity.",
        pct=risk,
        text=f"of the {fmt(ingredients)} analysed ingredients rely on a single supplier.",
    )

    c = st.columns(6, gap="medium")
    with c[0]: kpi("Active ingredients", fmt(ingredients), "Distinct in catalog")
    with c[1]: kpi("WHO essential", fmt(who_matched), "Matched WHO EML 2023")
    with c[2]: kpi("NDC products", fmt(products), f"{fmt(quarantined)} quarantined in Silver")
    with c[3]: kpi("Validated recalls", fmt(recalls), f"Across {fmt(firms)} firms")
    with c[4]: kpi("Ongoing recalls", fmt(ongoing), "Still open", dark=True)
    with c[5]: kpi("Class I recalls", fmt(class_i), "Highest hazard", dark=True)
    spacer(14)

    left, right = st.columns([1.65, 1], gap="medium")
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
                    fig = px.bar(
                        df,
                        x="total_products",
                        y="active_ingredient",
                        orientation="h",
                        color_discrete_sequence=[GREEN],
                        labels={"total_products": "Products", "active_ingredient": ""},
                    )
                    fig.update_traces(marker_line_width=0)
                    show_chart(fig, 360)
            else:
                st.info("The catalog response doesn't include ingredient and product counts.")
    with right:
        with st.container(border=True):
            heading("Recalls by class", "Split across FDA recall classes")
            if "classification" in recalls_df.columns and not recalls_df.empty:
                if "total_recalls" in recalls_df.columns:
                    cc = (
                        recalls_df.assign(classification=recalls_df["classification"].fillna("Unknown"))
                        .groupby("classification", as_index=False)["total_recalls"]
                        .sum()
                        .rename(columns={"classification": "Class", "total_recalls": "Recalls"})
                    )
                else:
                    cc = recalls_df["classification"].fillna("Unknown").value_counts().rename_axis("Class").reset_index(name="Recalls")
                fig = px.pie(cc, names="Class", values="Recalls", hole=0.6, color="Class", color_discrete_map=CLASS_COLORS)
                fig.update_traces(marker=dict(line=dict(color=SURFACE, width=3)))
                fig.update_layout(showlegend=True, legend=dict(orientation="h", y=-0.05, x=0.5, xanchor="center"))
                show_chart(fig, 360)
            else:
                st.info("No recall classification data yet.")

    spacer(14)
    b_left, b_right = st.columns([1.05, 1.35], gap="medium")
    with b_left:
        with st.container(border=True):
            heading("Top FDA recall root causes", "Total validated recalls grouped by reported defect category")
            if "recall_reason_category" in recalls_df.columns and not recalls_df.empty:
                rf = recalls_df.copy()
                if search:
                    rf = rf[rf["recall_reason_category"].astype(str).str.contains(search, case=False, na=False)]
                if "total_recalls" in rf.columns:
                    rc = (
                        rf.assign(recall_reason_category=rf["recall_reason_category"].fillna("Unknown"))
                        .groupby("recall_reason_category", as_index=False)["total_recalls"]
                        .sum()
                        .rename(columns={"recall_reason_category": "Reason", "total_recalls": "Recalls"})
                    )
                else:
                    rc = rf["recall_reason_category"].fillna("Unknown").value_counts().rename_axis("Reason").reset_index(name="Recalls")
                if rc.empty:
                    st.info("No recall root-cause categories match your search.")
                else:
                    rc["Reason"] = rc["Reason"].str.replace("_", " ").str.title()
                    fig = px.bar(
                        rc.sort_values("Recalls"),
                        x="Recalls",
                        y="Reason",
                        orientation="h",
                        color_discrete_sequence=[FOREST],
                        labels={"Recalls": "Recalls", "Reason": ""},
                    )
                    fig.update_traces(marker_line_width=0)
                    show_chart(fig, 320)
            else:
                st.info("No recall root-cause data yet.")

    with b_right:
        with st.container(border=True):
            if {"is_who_essential", "single_supplier_risk"}.issubset(catalog_df.columns) and not catalog_df.empty:
                wl = catalog_df[
                    risk_boolean(catalog_df["is_who_essential"]) & risk_boolean(catalog_df["single_supplier_risk"])
                ].copy()
                if search and "active_ingredient" in wl.columns:
                    wl = wl[wl["active_ingredient"].astype(str).str.contains(search, case=False, na=False)]
                heading(
                    "Critical watchlist: WHO essential + single supplier",
                    f"{len(wl)} essential medicines exposed to a single validated manufacturer",
                )
                cols_keep = [c for c in ["active_ingredient", "total_products", "dosage_forms", "marketing_categories"] if c in wl.columns]
                wl_view = wl[cols_keep].rename(
                    columns={
                        "active_ingredient": "Active Ingredient",
                        "total_products": "Products",
                        "dosage_forms": "Dosage Forms",
                        "marketing_categories": "Category",
                    }
                )
                render_table(wl_view, limit=50)
            else:
                heading("Critical watchlist", "WHO essential medicines with single-supplier exposure")
                st.info("WHO essential overlap columns are unavailable.")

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
    spacer(14)

    left, right = st.columns([1, 1.8], gap="medium")
    with left:
        with st.container(border=True):
            heading("Supplier risk split", "Single versus multiple suppliers")
            if "single_supplier_risk" in fc.columns and len(fc):
                rd = pd.DataFrame({"Status": ["Single supplier", "Multiple suppliers"], "Records": [risk_count, len(fc) - risk_count]})
                fig = px.pie(
                    rd,
                    names="Status",
                    values="Records",
                    hole=0.6,
                    color="Status",
                    color_discrete_map={"Single supplier": FOREST, "Multiple suppliers": MINT},
                )
                fig.update_traces(marker=dict(line=dict(color=SURFACE, width=3)))
                fig.update_layout(showlegend=True, legend=dict(orientation="h", y=-0.05, x=0.5, xanchor="center"))
                show_chart(fig, 330)
            else:
                st.info("No supplier risk data to show.")
    with right:
        with st.container(border=True):
            heading("Top ingredients by product count", "Highest validated product coverage")
            if {"active_ingredient", "total_products"}.issubset(fc.columns) and len(fc):
                top = fc.sort_values("total_products").tail(12)
                fig = px.bar(
                    top,
                    x="total_products",
                    y="active_ingredient",
                    orientation="h",
                    color_discrete_sequence=[GREEN],
                    labels={"total_products": "Products", "active_ingredient": ""},
                )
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
        cols = st.columns(max(len(vals), 1) + 4)
        chosen = [v for v, col in zip(vals, cols) if col.checkbox(v, value=True, key=f"cls_{v}")]
        fr = fr[fr["classification"].astype(str).isin(chosen)]

    total_recalls_sum = int(fr["total_recalls"].sum()) if "total_recalls" in fr.columns else len(fr)
    ongoing_total = int(fr["ongoing_recalls"].sum()) if "ongoing_recalls" in fr.columns else 0
    firms_total = int(fr["affected_firms_count"].sum()) if "affected_firms_count" in fr.columns else 0

    a, b, c = st.columns(3, gap="medium")
    with a: kpi("Validated recalls", fmt(total_recalls_sum), f"Across {fmt(len(fr))} risk segments")
    with b: kpi("Ongoing recalls", fmt(ongoing_total), "Still open", dark=True)
    with c: kpi("Affected firms", fmt(firms_total), "Summed across segments")
    spacer(14)

    left, right = st.columns(2, gap="medium")
    with left:
        with st.container(border=True):
            heading("Recalls by class", "FDA recall classification")
            if "classification" in fr.columns and len(fr):
                if "total_recalls" in fr.columns:
                    cnt = (
                        fr.assign(classification=fr["classification"].fillna("Unknown"))
                        .groupby("classification", as_index=False)["total_recalls"]
                        .sum()
                        .rename(columns={"classification": "Class", "total_recalls": "Recalls"})
                    )
                else:
                    cnt = fr["classification"].fillna("Unknown").value_counts().rename_axis("Class").reset_index(name="Recalls")
                fig = px.bar(cnt, x="Class", y="Recalls", color="Class", color_discrete_map=CLASS_COLORS)
                fig.update_traces(marker_line_width=0)
                show_chart(fig, 300)
            else:
                st.info("No classification data to show.")
    with right:
        with st.container(border=True):
            heading("Recall reasons", "Total recalls by reported root-cause category")
            if "recall_reason_category" in fr.columns and len(fr):
                if "total_recalls" in fr.columns:
                    rs = (
                        fr.assign(recall_reason_category=fr["recall_reason_category"].fillna("Unknown"))
                        .groupby("recall_reason_category", as_index=False)["total_recalls"]
                        .sum()
                        .sort_values("total_recalls", ascending=False)
                        .head(10)
                        .rename(columns={"recall_reason_category": "Reason", "total_recalls": "Recalls"})
                    )
                else:
                    rs = fr["recall_reason_category"].fillna("Unknown").value_counts().head(10).rename_axis("Reason").reset_index(name="Recalls")
                fig = px.bar(rs.sort_values("Recalls"), x="Recalls", y="Reason", orientation="h", color_discrete_sequence=[GREEN])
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

    if "rag_query_text" not in st.session_state:
        st.session_state.rag_query_text = ""
    if "rag_auto_submit" not in st.session_state:
        st.session_state.rag_auto_submit = False
    if "gemini_api_key" not in st.session_state:
        st.session_state.gemini_api_key = ""

    examples = [
        ("Progesterone recall (D-321-2016)", "What caused the recall of Progesterone 100 mg/mL (D-321-2016)?"),
        ("Amoxicillin in WHO EML", "What are the dosage forms and indications for amoxicillin in the WHO EML?"),
        ("سؤال عربي: سبب استدعاء البروجسترون", "ما هو سبب استدعاء دواء البروجسترون؟"),
        ("Guardrail test: Cairo insulin price", "What is the price of insulin in Cairo pharmacies today?"),
    ]

    form_col, result_col = st.columns([1, 1.65], gap="large")

    with form_col:
        with st.container(border=True):
            heading("Ask a question", "Answers come strictly from WHO EML 2023 & openFDA indexed records.")
            with st.form("rag_question_form", clear_on_submit=False):
                question = st.text_area(
                    "Your question",
                    value=st.session_state.rag_query_text,
                    placeholder="Example: What caused the recall of Progesterone 100 mg/mL (D-321-2016)?",
                    height=120,
                )
                top_k = st.selectbox("Supporting sources to retrieve", [3, 5, 7], index=0)
                submitted = st.form_submit_button("Ask assistant", use_container_width=True)

            with st.expander("✨ Gemini AI Synthesis (Optional)", expanded=False):
                st.text_input(
                    "GEMINI API Key",
                    type="password",
                    key="gemini_api_key",
                    placeholder="Paste Google Gemini API key (optional; uses offline mode if blank)",
                    help="Used only for this session to synthesize retrieved chunks with Gemini. Falls back automatically to verified offline extractive mode on error.",
                )

            st.markdown('<div class="q-hint">Quick sample questions</div>', unsafe_allow_html=True)
            def _select_sample_question(prompt_text: str) -> None:
                st.session_state.rag_query_text = prompt_text
                st.session_state.rag_auto_submit = True

            ex_cols = st.columns(2, gap="small")
            for idx, (label, prompt_text) in enumerate(examples):
                with ex_cols[idx % 2]:
                    st.button(
                        label,
                        key=f"ex_q_{idx}",
                        use_container_width=True,
                        on_click=_select_sample_question,
                        args=(prompt_text,),
                    )

    run_query = False
    active_question = question.strip()
    if submitted:
        st.session_state.rag_query_text = active_question
        run_query = True
    elif st.session_state.rag_auto_submit:
        active_question = st.session_state.rag_query_text.strip()
        st.session_state.rag_auto_submit = False
        run_query = True

    with result_col:
        if not run_query:
            with st.container(border=True):
                heading("Your answer will appear here", "Choose a quick sample question on the left or type your own regulatory query.")
                st.markdown(
                    """
**What this assistant answers:**
- **FDA Drug Recalls:** recall numbers (`D-321-2016`), root causes, hazard classes, and recalling firms.
- **openFDA NDC Catalog:** active ingredients, strengths, dosage forms, and manufacturers (`NDC 10738-154`).
- **WHO Essential Medicines List (2023):** dosage forms, indications, AWaRe antibiotic groups, and safety warnings (English & Arabic).

*Personal medical prescriptions and live local pharmacy retail prices are automatically declined under the Zero-Mock Policy.*
"""
                )
            return
        if not active_question:
            st.warning("Enter a question first.")
            return

        gemini_key_clean = (st.session_state.get("gemini_api_key") or "").strip() or None
        with st.spinner("Searching the knowledge base..."):
            response = post_api_data(
                "/api/v1/rag/ask",
                {
                    "query": active_question,
                    "top_k": top_k,
                    "gemini_api_key": gemini_key_clean,
                    "use_llm": True,
                },
            )
        if not response:
            return

        status = response.get("status", "unknown")
        answer = response.get("answer", "")
        confidence = response.get("confidence_score")
        disclaimer = response.get("scope_disclaimer")
        generation_mode = response.get("generation_mode", "extractive" if status == "answered" else "guardrail")
        llm_notice = response.get("llm_notice")
        sources = response.get("sources", [])

        if generation_mode == "gemini":
            badge_text, badge_cls = "Gemini AI · Citation-Grounded", "gemini"
        elif generation_mode == "openai":
            badge_text, badge_cls = "OpenAI · Citation-Grounded", "gemini"
        elif generation_mode == "guardrail" or status == "no_answer":
            badge_text, badge_cls = "Zero-Mock / Scope Guardrail", "guardrail"
        else:
            badge_text, badge_cls = "Verified Extractive Mode (Offline)", "extractive"

        with st.container(border=True):
            heading("Answer", f"Query: {active_question}")
            st.markdown(f'<span class="engine-badge {badge_cls}">{badge_text}</span>', unsafe_allow_html=True)
            if llm_notice:
                st.warning(llm_notice)
            if status == "answered":
                st.markdown(answer or "An answer was returned.")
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
                    with st.expander(f"{i}. {src.get('title', f'Source {i}')}  —  Page {src.get('page', 'N/A')} (score: {src.get('score', 'N/A')})"):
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
