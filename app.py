# ============================================================
# Dashboard BI – Ulasan Produk Tokopedia 2019
# Light Premium Theme | Cross-filtering | Multi-chart | AI Summary
# ============================================================
import streamlit as st
import pandas as pd
import os
import re
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from collections import Counter

# ============================================================
# 1. KONFIGURASI HALAMAN
# ============================================================
st.set_page_config(
    page_title="Tokopedia Analytics",
    page_icon="🟢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. CUSTOM CSS – Light Premium Theme (Sage/Emerald)
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Instrument+Serif:ital@0;1&display=swap');

:root {
    --bg:           #f0f4f1;
    --bg-card:      #ffffff;
    --bg-surface:   #e8efe9;
    --bg-hover:     #f5f9f6;
    --accent:       #1a7a45;
    --accent-light: #e6f4ec;
    --accent-mid:   #a8d5b8;
    --accent-dark:  #0f5230;
    --text-primary: #0d1f14;
    --text-secondary:#4a6b55;
    --text-muted:   #8aab95;
    --border:       #d4e4d9;
    --border-strong:#b0ccba;
    --red:          #d94040;
    --red-light:    #fdeaea;
    --yellow:       #c8820a;
    --yellow-light: #fdf3e0;
    --blue:         #2563a8;
    --blue-light:   #e8f0fb;
    --purple:       #7c3aed;
    --purple-light: #f0ebff;
    --orange:       #d45f1a;
    --orange-light: #fdf0e8;
    --shadow-sm:    0 1px 3px rgba(0,0,0,.07), 0 1px 2px rgba(0,0,0,.04);
    --shadow:       0 4px 16px rgba(0,0,0,.08), 0 1px 4px rgba(0,0,0,.05);
    --shadow-lg:    0 8px 32px rgba(0,0,0,.10);
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text-primary) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

[data-testid="stSidebar"] {
    background: var(--bg-card) !important;
    border-right: 1px solid var(--border) !important;
    box-shadow: var(--shadow-sm) !important;
}
[data-testid="stSidebar"] * { color: var(--text-primary) !important; }

/* HEADER */
.dash-header {
    background: linear-gradient(135deg, #1a7a45 0%, #0f5230 60%, #0a3d22 100%);
    border-radius: 20px;
    padding: 36px 48px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
    box-shadow: var(--shadow-lg);
}
.dash-header::before {
    content:''; position:absolute; top:-80px; right:-80px;
    width:280px; height:280px;
    background: radial-gradient(circle, rgba(255,255,255,.08) 0%, transparent 70%);
    border-radius:50%;
}
.dash-header::after {
    content:''; position:absolute; bottom:-50px; left:30%;
    width:400px; height:200px;
    background: radial-gradient(ellipse, rgba(255,255,255,.04) 0%, transparent 70%);
}
.dash-title {
    font-family:'Plus Jakarta Sans',sans-serif;
    font-size:2.5rem; font-weight:800;
    color:#ffffff; margin:0; line-height:1.1;
    letter-spacing:-1px;
}
.dash-title span { color:#7de8a8; }
.dash-subtitle { color:rgba(255,255,255,.65); font-size:.95rem; margin-top:8px; font-weight:400; }
.dash-meta { display:flex; gap:20px; margin-top:20px; flex-wrap:wrap; }
.dash-meta-item {
    background:rgba(255,255,255,.12); border:1px solid rgba(255,255,255,.18);
    border-radius:10px; padding:8px 16px;
    color:rgba(255,255,255,.9); font-size:.82rem; font-weight:600;
}

/* KPI CARDS */
.kpi-row { display:grid; grid-template-columns:repeat(5,1fr); gap:14px; margin-bottom:28px; }
.kpi-card {
    background:var(--bg-card);
    border:1px solid var(--border);
    border-radius:16px; padding:22px 20px;
    box-shadow:var(--shadow-sm);
    position:relative; overflow:hidden;
    transition: transform .2s, box-shadow .2s;
    cursor:default;
}
.kpi-card:hover { transform:translateY(-3px); box-shadow:var(--shadow); }
.kpi-card .accent-bar {
    position:absolute; top:0; left:0; right:0; height:3px;
    border-radius:16px 16px 0 0;
}
.kpi-icon { font-size:1.6rem; margin-bottom:10px; display:block; }
.kpi-value {
    font-family:'Plus Jakarta Sans',sans-serif;
    font-size:2rem; font-weight:800;
    color:var(--text-primary); line-height:1; margin-bottom:4px;
}
.kpi-value.green  { color:var(--accent); }
.kpi-value.red    { color:var(--red); }
.kpi-value.yellow { color:var(--yellow); }
.kpi-value.blue   { color:var(--blue); }
.kpi-label { color:var(--text-secondary); font-size:.78rem; font-weight:600; text-transform:uppercase; letter-spacing:.6px; }
.kpi-sub   { font-size:.75rem; margin-top:6px; padding:2px 9px; border-radius:20px; display:inline-block; font-weight:600; }
.kpi-sub.pos   { background:var(--accent-light); color:var(--accent-dark); }
.kpi-sub.neg   { background:var(--red-light);    color:var(--red); }
.kpi-sub.neu   { background:var(--yellow-light); color:var(--yellow); }
.kpi-sub.blue  { background:var(--blue-light);   color:var(--blue); }

/* SECTION HEADER */
.sec-head {
    font-family:'Plus Jakarta Sans',sans-serif;
    font-size:1.1rem; font-weight:800;
    color:var(--text-primary);
    display:flex; align-items:center; gap:10px;
    margin:28px 0 14px;
}
.sec-head::after { content:''; flex:1; height:1px; background:var(--border-strong); }

/* CHART CARD */
.chart-card {
    background:var(--bg-card);
    border:1px solid var(--border);
    border-radius:16px; padding:6px 6px 2px;
    box-shadow:var(--shadow-sm);
    margin-bottom:14px;
    transition:box-shadow .2s;
}
.chart-card:hover { box-shadow:var(--shadow); }

/* DIVIDER */
.divider { height:1px; background:var(--border); margin:24px 0; }

/* CF BADGES */
.cf-wrap { display:flex; flex-wrap:wrap; gap:6px; margin-bottom:10px; }
.cf-badge {
    background:var(--accent-light); border:1px solid var(--accent-mid);
    color:var(--accent-dark); padding:4px 13px;
    border-radius:20px; font-size:.75rem; font-weight:700;
}

/* COMMENT CARD */
.cmt-card {
    background:var(--bg-card);
    border:1px solid var(--border);
    border-radius:14px; padding:16px 20px;
    margin-bottom:10px;
    box-shadow:var(--shadow-sm);
    transition:box-shadow .2s;
}
.cmt-card:hover { box-shadow:var(--shadow); }

/* AI SUMMARY */
.ai-box {
    background: linear-gradient(135deg, var(--accent-light), #f0f9f4);
    border:1px solid var(--accent-mid);
    border-radius:16px; padding:20px 24px;
    margin-bottom:16px;
}
.ai-box-title {
    font-weight:800; font-size:.9rem;
    color:var(--accent-dark); margin-bottom:8px;
    display:flex; align-items:center; gap:8px;
}
.ai-result {
    color:var(--text-primary); font-size:.9rem;
    line-height:1.7; white-space:pre-wrap;
}

/* INSIGHT BOX */
.insight-row { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; margin:16px 0; }
.insight-card {
    background:var(--bg-card); border:1px solid var(--border);
    border-radius:14px; padding:18px; box-shadow:var(--shadow-sm);
}
.insight-num { font-size:1.5rem; font-weight:800; margin-bottom:4px; }
.insight-label { font-size:.78rem; color:var(--text-secondary); font-weight:600; text-transform:uppercase; }
.insight-desc { font-size:.82rem; color:var(--text-muted); margin-top:4px; }

/* SIDEBAR */
.sb-brand {
    font-family:'Plus Jakarta Sans',sans-serif;
    font-size:1.05rem; font-weight:800;
    color:var(--accent) !important;
    padding:0 0 12px;
    border-bottom:1px solid var(--border);
    margin-bottom:16px;
}
[data-testid="stButton"] button {
    background:var(--accent-light) !important;
    border:1px solid var(--accent-mid) !important;
    color:var(--accent-dark) !important;
    border-radius:10px !important;
    font-family:'Plus Jakarta Sans',sans-serif !important;
    font-weight:700 !important;
}
[data-testid="stButton"] button:hover {
    background:var(--accent-mid) !important;
}
[data-testid="stRadio"] label, [data-testid="stSelectbox"] label {
    color:var(--text-secondary) !important;
    font-size:.85rem !important; font-weight:600 !important;
}
[data-testid="stExpander"] summary {
    background:var(--bg-surface) !important;
    border:1px solid var(--border) !important;
    border-radius:12px !important;
    color:var(--text-primary) !important;
    font-weight:700 !important;
}

/* PROGRESS BAR */
.prog-wrap { margin:6px 0; }
.prog-label { display:flex; justify-content:space-between; font-size:.8rem; margin-bottom:4px; color:var(--text-secondary); font-weight:600; }
.prog-track { background:var(--bg-surface); border-radius:20px; height:8px; overflow:hidden; }
.prog-fill  { height:8px; border-radius:20px; transition:width .8s ease; }

#MainMenu, footer, header { visibility:hidden; }
[data-testid="stDecoration"] { display:none; }

.js-plotly-plot .plotly .bg { fill:transparent !important; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. PLOTLY LIGHT THEME
# ============================================================
PLOTLY_THEME = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family='Plus Jakarta Sans', color='#4a6b55', size=12),
    colorway=['#1a7a45','#2563a8','#c8820a','#d45f1a','#7c3aed','#d94040','#0891b2','#be185d'],
    hoverlabel=dict(bgcolor='#ffffff', bordercolor='#d4e4d9', font=dict(color='#0d1f14', family='Plus Jakarta Sans')),
    margin=dict(l=16, r=16, t=48, b=16),
)
_XA = dict(gridcolor='#e8efe9', linecolor='#d4e4d9', tickcolor='#b0ccba', zerolinecolor='#d4e4d9')
_YA = dict(gridcolor='#e8efe9', linecolor='#d4e4d9', tickcolor='#b0ccba', zerolinecolor='#d4e4d9')
_LG = dict(bgcolor='rgba(255,255,255,.9)', bordercolor='#d4e4d9', borderwidth=1, font=dict(color='#4a6b55'))

def apply_theme(fig, title=None, **kw):
    tv = dict(text=title, font=dict(family='Plus Jakarta Sans', color='#0d1f14', size=14, weight=700), x=0.02, xanchor='left') if title else {}
    fig.update_layout(**PLOTLY_THEME, title=tv,
        legend={**_LG, **kw.pop('legend', {})},
        xaxis={**_XA, **kw.pop('xaxis', {})},
        yaxis={**_YA, **kw.pop('yaxis', {})}, **kw)

CAT_CLR = {'elektronik':'#2563a8','fashion':'#7c3aed','olahraga':'#1a7a45','handphone':'#c8820a','pertukangan':'#d45f1a'}
SENT_CLR = {'Positif':'#1a7a45','Netral':'#c8820a','Negatif':'#d94040'}
RAT_CLR  = {1:'#d94040',2:'#d45f1a',3:'#c8820a',4:'#6dbf82',5:'#1a7a45'}

# ============================================================
# 4. HELPERS
# ============================================================
def parse_sold(s):
    s = str(s).strip().lower().replace(',','.')
    if 'jt' in s: return int(float(s.replace('jt',''))*1_000_000)
    elif 'rb' in s: return int(float(s.replace('rb',''))*1_000)
    try: return int(float(s))
    except: return 0

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df = df.rename(columns={'Unnamed: 0':'review_id'})
    df['sold_num']    = df['sold'].apply(parse_sold)
    df['review_len']  = df['text'].fillna('').str.len()
    df['sentimen']    = df['rating'].apply(lambda r:'Positif' if r>=4 else ('Netral' if r==3 else 'Negatif'))
    df['shop_name']   = df['product_url'].str.extract(r'tokopedia\.com/([^/]+)/')
    df['rating_label']= df['rating'].apply(lambda r:'⭐'*r)
    df['word_count']  = df['text'].fillna('').apply(lambda t: len(t.split()))
    df['has_text']    = df['text'].fillna('').str.strip().str.len() > 5
    return df

@st.cache_data
def get_top_keywords(series, n=60, stopwords=None):
    sw = stopwords or set(['yang','dan','di','ke','dari','ini','itu','dengan','untuk','pada','ada','tidak','ya','juga','sudah','saya','aja','banget','sangat','sekali','bisa','tapi','tp','dgn','dg','yg','sy','kl','kalo','kalau','barang','produk','paket','order','pesanan','seller','penjual','beli','harga','sesuai','puas','bagus','mantap','oke','ok','mantul','keren','buruk','jelek','rusak','kurang','lebih','seperti','spt','sama','gak','nggak','ga','udah','belum','lagi','masih','nya','nya,','nih','sih','loh','deh','kan'])
    words = []
    for t in series.fillna(''):
        words += [w.lower().strip('.,!?;:()[]"\'') for w in t.split() if len(w)>3 and w.lower() not in sw]
    return Counter(words).most_common(n)

def apply_cf(df, exclude=None):
    ex = exclude or []
    for col, sk, dc in [('category','cf_cat','category'),('rating','cf_rat','rating'),('sentimen','cf_sent','sentimen')]:
        if col in ex: continue
        v = st.session_state.get(sk)
        if v is not None and dc in df.columns:
            df = df[df[dc]==v]
    return df

def reset_cf():
    for k in ['cf_cat','cf_rat','cf_sent']: st.session_state[k]=None

def click_val(ev, key='x'):
    if ev and ev.get('selection') and ev['selection'].get('points'):
        p=ev['selection']['points'][0]
        return p.get(key) or p.get('label') or p.get('location')
    return None

def fmt(n):
    if n>=1_000_000: return f"{n/1_000_000:.1f}jt"
    elif n>=1_000: return f"{n/1_000:.1f}rb"
    return str(int(n))

# ============================================================
# 5. SESSION STATE
# ============================================================
for k,v in {'data_loaded':False,'df':None,'cf_cat':None,'cf_rat':None,'cf_sent':None,'active_tab':0}.items():
    if k not in st.session_state: st.session_state[k]=v

# ============================================================
# PAGE 1: UPLOAD
# ============================================================
if not st.session_state.data_loaded:
    st.markdown("""
    <div class="dash-header" style="text-align:center;padding:72px 40px">
        <p class="dash-title" style="text-align:center;font-size:3rem">Tokopedia <span>Analytics</span></p>
        <p class="dash-subtitle" style="text-align:center;font-size:1.05rem;margin-top:12px">
            Intelligence Dashboard · Product Reviews 2019
        </p>
    </div>""", unsafe_allow_html=True)

    col_a,col_b,col_c = st.columns([1,2,1])
    with col_b:
        uploaded_file = st.file_uploader("Unggah file CSV ulasan Tokopedia", type=['csv'])
        if uploaded_file:
            if st.button("🚀 Muat Dashboard", use_container_width=True):
                os.makedirs("data",exist_ok=True)
                path = os.path.join("data",uploaded_file.name)
                with open(path,"wb") as f: f.write(uploaded_file.getbuffer())
                with st.spinner("Memproses data…"):
                    st.session_state.df = load_data(path)
                    st.session_state.data_loaded = True
                    st.rerun()

# ============================================================
# PAGE 2: DASHBOARD
# ============================================================
else:
    df_raw = st.session_state.df

    # ── SIDEBAR ──────────────────────────────────────────────
    st.sidebar.markdown('<div class="sb-brand">🟢 Tokopedia Analytics</div>', unsafe_allow_html=True)
    if st.sidebar.button("📂 Ganti Dataset"):
        st.session_state.data_loaded=False; st.session_state.df=None; reset_cf(); st.rerun()

    st.sidebar.markdown("### Filter Global")
    all_cat = sorted(df_raw['category'].unique())
    sel_cat = st.sidebar.multiselect("Kategori", all_cat, default=all_cat)

    all_rat = sorted(df_raw['rating'].unique())
    sel_rat = st.sidebar.multiselect("Rating", all_rat, default=all_rat)

    sel_sent = st.sidebar.multiselect("Sentimen",['Positif','Netral','Negatif'],default=['Positif','Netral','Negatif'])

    min_s,max_s = int(df_raw['sold_num'].min()),int(df_raw['sold_num'].max())
    sold_range  = st.sidebar.slider("Rentang Terjual", min_s,max_s,(min_s,max_s))

    st.sidebar.markdown("---")
    if any(st.session_state.get(k) for k in ['cf_cat','cf_rat','cf_sent']):
        if st.sidebar.button("✕ Reset Cross-Filter"): reset_cf(); st.rerun()

    # Apply global filters
    df_base = df_raw[
        df_raw['category'].isin(sel_cat) &
        df_raw['rating'].isin(sel_rat) &
        df_raw['sentimen'].isin(sel_sent) &
        (df_raw['sold_num']>=sold_range[0]) &
        (df_raw['sold_num']<=sold_range[1])
    ].copy()

    # ── HEADER ───────────────────────────────────────────────
    n_rows,n_cat = len(df_base), df_base['category'].nunique()
    st.markdown(f"""
    <div class="dash-header">
        <p class="dash-title">Tokopedia <span>Analytics</span></p>
        <p class="dash-subtitle">Product Reviews Intelligence · Dataset 2019</p>
        <div class="dash-meta">
            <span class="dash-meta-item">📊 {n_rows:,} ulasan aktif</span>
            <span class="dash-meta-item">🏷️ {n_cat} kategori</span>
            <span class="dash-meta-item">📦 {df_base['product_id'].nunique():,} produk</span>
            <span class="dash-meta-item">🏪 {df_base['shop_name'].nunique():,} toko</span>
        </div>
    </div>""", unsafe_allow_html=True)

    # ── CF BADGES ────────────────────────────────────────────
    cf_map = {'cf_cat':'Kategori','cf_rat':'Rating','cf_sent':'Sentimen'}
    aktif  = {k:v for k,v in cf_map.items() if st.session_state.get(k) is not None}
    if aktif:
        badges = "".join(f'<span class="cf-badge">✦ {lbl}: {st.session_state[k]}</span>' for k,lbl in aktif.items())
        st.markdown(f'<div class="cf-wrap">{badges}</div>', unsafe_allow_html=True)
        st.caption("Klik elemen yang sama untuk toggle · Reset di sidebar")

    # ── KPI ──────────────────────────────────────────────────
    df_kpi    = apply_cf(df_base)
    t_rev     = len(df_kpi)
    t_prod    = df_kpi['product_id'].nunique()
    avg_rat   = df_kpi['rating'].mean()
    t_sold    = df_kpi['sold_num'].sum()
    pct_pos   = (df_kpi['sentimen']=='Positif').mean()*100
    pct_neg   = (df_kpi['sentimen']=='Negatif').mean()*100
    avg_wc    = df_kpi['word_count'].mean()
    pct_txt   = df_kpi['has_text'].mean()*100

    st.markdown(f"""
    <div class="kpi-row">
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#1a7a45,#6dbf82)"></div>
            <span class="kpi-icon">💬</span>
            <div class="kpi-value green">{t_rev:,}</div>
            <div class="kpi-label">Total Ulasan</div>
            <span class="kpi-sub blue">Dataset 2019</span>
        </div>
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#2563a8,#6ca3e0)"></div>
            <span class="kpi-icon">📦</span>
            <div class="kpi-value blue">{t_prod:,}</div>
            <div class="kpi-label">Produk Unik</div>
        </div>
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#c8820a,#f0b04a)"></div>
            <span class="kpi-icon">⭐</span>
            <div class="kpi-value yellow">{avg_rat:.2f}</div>
            <div class="kpi-label">Avg Rating</div>
            <span class="kpi-sub neu">dari 5.0</span>
        </div>
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#1a7a45,#6dbf82)"></div>
            <span class="kpi-icon">🛒</span>
            <div class="kpi-value green">{fmt(t_sold)}</div>
            <div class="kpi-label">Total Terjual</div>
        </div>
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#1a7a45,#d94040)"></div>
            <span class="kpi-icon">✅</span>
            <div class="kpi-value green">{pct_pos:.1f}%</div>
            <div class="kpi-label">Ulasan Positif</div>
            <span class="kpi-sub neg">🔴 {pct_neg:.1f}% negatif</span>
        </div>
    </div>""", unsafe_allow_html=True)

    # Second KPI row
    st.markdown(f"""
    <div class="kpi-row" style="margin-top:-14px">
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#7c3aed,#b07bef)"></div>
            <span class="kpi-icon">✍️</span>
            <div class="kpi-value" style="color:#7c3aed">{avg_wc:.1f}</div>
            <div class="kpi-label">Avg Kata/Ulasan</div>
        </div>
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#0891b2,#67d0ea)"></div>
            <span class="kpi-icon">📝</span>
            <div class="kpi-value" style="color:#0891b2">{pct_txt:.1f}%</div>
            <div class="kpi-label">Ulasan Berisi Teks</div>
        </div>
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#d45f1a,#f0a06a)"></div>
            <span class="kpi-icon">🏪</span>
            <div class="kpi-value" style="color:#d45f1a">{df_kpi['shop_name'].nunique():,}</div>
            <div class="kpi-label">Toko Aktif</div>
        </div>
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#d94040,#f08080)"></div>
            <span class="kpi-icon">⚠️</span>
            <div class="kpi-value red">{(df_kpi['sentimen']=='Negatif').sum():,}</div>
            <div class="kpi-label">Ulasan Negatif</div>
        </div>
        <div class="kpi-card">
            <div class="accent-bar" style="background:linear-gradient(90deg,#c8820a,#f0b04a)"></div>
            <span class="kpi-icon">🔄</span>
            <div class="kpi-value yellow">{(df_kpi['sentimen']=='Netral').sum():,}</div>
            <div class="kpi-label">Ulasan Netral</div>
        </div>
    </div>""", unsafe_allow_html=True)

    # ──────────────────────────────────────────────────────────
    # TABS
    # ──────────────────────────────────────────────────────────
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Distribusi", "🏆 Top Performers", "🔬 Analisis Mendalam",
        "📝 Kualitas Teks", "💬 Per Komentar"
    ])

    # ══════════════════════════════════════════════════════════
    # TAB 1: DISTRIBUSI
    # ══════════════════════════════════════════════════════════
    with tab1:
        st.markdown('<div class="sec-head">📊 Distribusi Ulasan, Sentimen & Rating</div>', unsafe_allow_html=True)
        c1,c2,c3 = st.columns([2,1.5,1.5])

        with c1:
            df_c1 = apply_cf(df_base, exclude=['category'])
            kat = df_c1.groupby('category').agg(
                Ulasan=('review_id','count'), AvgRating=('rating','mean'), Terjual=('sold_num','sum')
            ).reset_index().sort_values('Ulasan', ascending=True)
            sel_c = st.session_state.cf_cat
            bars = []
            for _,row in kat.iterrows():
                op = 1.0 if (sel_c is None or row['category']==sel_c) else 0.2
                bars.append(go.Bar(
                    y=[row['category'].title()], x=[row['Ulasan']], orientation='h',
                    name=row['category'].title(),
                    marker_color=CAT_CLR.get(row['category'],'#888'), opacity=op,
                    customdata=[[row['AvgRating'],row['Terjual']]],
                    hovertemplate="<b>%{y}</b><br>Ulasan: <b>%{x:,}</b><br>⭐ %{customdata[0]:.2f}<br>Terjual: %{customdata[1]:,}<extra></extra>"
                ))
            fig1=go.Figure(bars)
            apply_theme(fig1, title="Ulasan per Kategori", showlegend=False)
            e1=st.plotly_chart(fig1, use_container_width=True, on_select="rerun", key="ch_cat")
            cv=click_val(e1,'y')
            if cv:
                raw=cv.lower()
                matched=next((c for c in df_base['category'].unique() if c.lower()==raw),raw)
                st.session_state.cf_cat = None if st.session_state.cf_cat==matched else matched
                st.rerun()

        with c2:
            df_c2 = apply_cf(df_base, exclude=['sentimen'])
            sent = df_c2.groupby('sentimen').agg(N=('review_id','count')).reset_index()
            sel_s = st.session_state.cf_sent
            pull = [0.12 if (sel_s and r['sentimen']==sel_s) else 0 for _,r in sent.iterrows()]
            fig2 = go.Figure(go.Pie(
                labels=sent['sentimen'], values=sent['N'],
                hole=0.52, pull=pull,
                marker_colors=[SENT_CLR.get(s,'#888') for s in sent['sentimen']],
                hovertemplate="<b>%{label}</b><br>%{value:,} · %{percent}<extra></extra>",
                textinfo='label+percent', textfont_size=11,
            ))
            apply_theme(fig2, title="Distribusi Sentimen",
                        annotations=[dict(text=f"<b>{len(df_c2):,}</b>",x=0.5,y=0.5,showarrow=False,font=dict(size=16,color='#0d1f14'))])
            e2=st.plotly_chart(fig2, use_container_width=True, on_select="rerun", key="ch_sent")
            sv=click_val(e2,'label')
            if sv:
                st.session_state.cf_sent = None if st.session_state.cf_sent==sv else sv; st.rerun()

        with c3:
            df_c3 = apply_cf(df_base, exclude=['rating'])
            rat_d = df_c3.groupby('rating').agg(N=('review_id','count')).reset_index()
            sel_r = st.session_state.cf_rat
            pull_r = [0.12 if (sel_r and r['rating']==sel_r) else 0 for _,r in rat_d.iterrows()]
            fig3 = go.Figure(go.Pie(
                labels=[f"★{int(r)}" for r in rat_d['rating']], values=rat_d['N'],
                hole=0.52, pull=pull_r,
                marker_colors=[RAT_CLR.get(int(r),'#888') for r in rat_d['rating']],
                hovertemplate="<b>%{label}</b><br>%{value:,} · %{percent}<extra></extra>",
                textinfo='label+percent', textfont_size=11,
            ))
            avg_r=df_c3['rating'].mean()
            apply_theme(fig3, title="Distribusi Rating",
                        annotations=[dict(text=f"<b>⭐{avg_r:.1f}</b>",x=0.5,y=0.5,showarrow=False,font=dict(size=14,color='#0d1f14'))])
            e3=st.plotly_chart(fig3, use_container_width=True, on_select="rerun", key="ch_rat")
            rv=click_val(e3,'label')
            if rv:
                try:
                    rn=int(rv.replace('★','').strip())
                    st.session_state.cf_rat = None if st.session_state.cf_rat==rn else rn; st.rerun()
                except: pass

        # Treemap + Funnel
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        st.markdown('<div class="sec-head">🗺️ Treemap & Funnel Sentimen</div>', unsafe_allow_html=True)
        d1,d2 = st.columns([3,2])

        with d1:
            df_tm = apply_cf(df_base)
            tm = df_tm.groupby(['category','sentimen']).agg(N=('review_id','count')).reset_index()
            tm['cat_title'] = tm['category'].str.title()
            fig_tm = px.treemap(
                tm, path=['cat_title','sentimen'], values='N',
                color='sentimen', color_discrete_map=SENT_CLR,
                title="Treemap: Kategori × Sentimen",
            )
            fig_tm.update_traces(
                textinfo='label+value+percent entry',
                hovertemplate="<b>%{label}</b><br>%{value:,} ulasan<br>%{percentParent:.1%} dari kategori<extra></extra>"
            )
            apply_theme(fig_tm)
            st.plotly_chart(fig_tm, use_container_width=True, key="ch_treemap")

        with d2:
            df_fn = apply_cf(df_base)
            fn_data = [
                ('Total Ulasan', len(df_fn)),
                ('Ada Teks', df_fn['has_text'].sum()),
                ('Positif', (df_fn['sentimen']=='Positif').sum()),
                ('Rating 4+', (df_fn['rating']>=4).sum()),
                ('Rating 5', (df_fn['rating']==5).sum()),
            ]
            fn_df = pd.DataFrame(fn_data, columns=['stage','n'])
            fig_fn = go.Figure(go.Funnel(
                y=fn_df['stage'], x=fn_df['n'],
                textinfo='value+percent initial',
                marker=dict(color=['#2563a8','#1a7a45','#6dbf82','#a8d5b8','#e6f4ec'],
                            line=dict(color='white',width=1)),
                connector=dict(line=dict(color='#d4e4d9',width=1.5)),
                hovertemplate="<b>%{y}</b><br>%{x:,} ulasan<extra></extra>"
            ))
            apply_theme(fig_fn, title="Funnel Kualitas Ulasan")
            st.plotly_chart(fig_fn, use_container_width=True, key="ch_funnel")

    # ══════════════════════════════════════════════════════════
    # TAB 2: TOP PERFORMERS
    # ══════════════════════════════════════════════════════════
    with tab2:
        col_m,_,__ = st.columns([1.5,3,3])
        with col_m:
            metric_opt = st.selectbox("Metrik",["Jumlah Ulasan","Total Terjual","Rata-rata Rating"],label_visibility="collapsed")
        sort_map = {"Jumlah Ulasan":"Ulasan","Total Terjual":"Terjual","Rata-rata Rating":"AvgRating"}
        sc = sort_map[metric_opt]

        st.markdown('<div class="sec-head">🏆 Top Produk & Toko</div>', unsafe_allow_html=True)
        t1,t2 = st.columns(2)

        with t1:
            df_tp = apply_cf(df_base)
            prod = df_tp.groupby(['product_name','category']).agg(
                Ulasan=('review_id','count'),Terjual=('sold_num','sum'),AvgRating=('rating','mean')
            ).reset_index()
            top10 = prod.sort_values(sc,ascending=False).head(10).sort_values(sc,ascending=True)
            top10['label'] = top10['product_name'].str[:40]+'…'
            bars_p=[]
            for cat in top10['category'].unique():
                sub=top10[top10['category']==cat]
                bars_p.append(go.Bar(
                    y=sub['label'],x=sub[sc],orientation='h',name=cat.title(),
                    marker_color=CAT_CLR.get(cat,'#888'),
                    customdata=sub[['Ulasan','Terjual','AvgRating']].values,
                    hovertemplate="<b>%{y}</b><br>Ulasan:%{customdata[0]:,} Terjual:%{customdata[1]:,} ⭐%{customdata[2]:.2f}<extra></extra>"
                ))
            fig_tp=go.Figure(bars_p)
            apply_theme(fig_tp,title="Top 10 Produk",barmode='stack',showlegend=True,xaxis_title=metric_opt,yaxis_title="",
                        legend=dict(orientation='h',y=-0.18,font=dict(size=10)))
            st.plotly_chart(fig_tp, use_container_width=True, key="ch_tp")

        with t2:
            df_ts = apply_cf(df_base)
            shop = df_ts.groupby('shop_name').agg(
                Ulasan=('review_id','count'),Terjual=('sold_num','sum'),AvgRating=('rating','mean'),Produk=('product_id','nunique')
            ).reset_index().sort_values(sc,ascending=False).head(10).sort_values(sc,ascending=True)
            fig_sh=go.Figure(go.Bar(
                y=shop['shop_name'],x=shop[sc],orientation='h',
                marker=dict(color=shop[sc],colorscale=[[0,'#e6f4ec'],[0.5,'#6dbf82'],[1,'#1a7a45']],showscale=False),
                customdata=shop[['Ulasan','Terjual','AvgRating','Produk']].values,
                hovertemplate="<b>%{y}</b><br>Ulasan:%{customdata[0]:,} ⭐%{customdata[2]:.2f}<extra></extra>"
            ))
            apply_theme(fig_sh,title="Top 10 Toko",xaxis_title=metric_opt,yaxis_title="")
            st.plotly_chart(fig_sh, use_container_width=True, key="ch_sh")

        # Gauge per kategori
        st.markdown('<div class="sec-head">🎯 Gauge Avg Rating per Kategori</div>', unsafe_allow_html=True)
        df_gcat = apply_cf(df_base)
        cat_rat = df_gcat.groupby('category')['rating'].mean()
        n_cat_g = len(cat_rat)
        cols_g = st.columns(n_cat_g)
        for i,(cat,avg) in enumerate(cat_rat.items()):
            with cols_g[i]:
                fig_g = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=round(avg,2),
                    title=dict(text=cat.title(), font=dict(size=13,color='#0d1f14',family='Plus Jakarta Sans')),
                    gauge=dict(
                        axis=dict(range=[0,5],tickcolor='#b0ccba'),
                        bar=dict(color=CAT_CLR.get(cat,'#1a7a45'),thickness=0.25),
                        bgcolor='#f0f4f1',
                        steps=[
                            dict(range=[0,2.5],color='#fdeaea'),
                            dict(range=[2.5,3.5],color='#fdf3e0'),
                            dict(range=[3.5,5],color='#e6f4ec'),
                        ],
                        threshold=dict(line=dict(color='#1a7a45',width=3),thickness=0.75,value=4),
                    ),
                    number=dict(suffix="/5",font=dict(size=20,color='#0d1f14'))
                ))
                fig_g.update_layout(paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',
                                    margin=dict(l=10,r=10,t=50,b=10),height=180)
                st.plotly_chart(fig_g, use_container_width=True, key=f"g_{cat}")

        # Radar chart per kategori
        st.markdown('<div class="sec-head">🕸️ Radar Perbandingan Kategori</div>', unsafe_allow_html=True)
        df_rad = apply_cf(df_base)
        rad_agg = df_rad.groupby('category').agg(
            AvgRating=('rating','mean'),
            PctPositif=('sentimen',lambda x:(x=='Positif').mean()*5),
            AvgWordCount=('word_count',lambda x:x.mean()/10),
            Terjual=('sold_num',lambda x:x.sum()/df_rad['sold_num'].sum()*5),
            JumlahUlasan=('review_id',lambda x:len(x)/len(df_rad)*5),
        ).reset_index()
        cats_r = rad_agg['category'].tolist()
        metrics_r = ['AvgRating','PctPositif','AvgWordCount','Terjual','JumlahUlasan']
        labels_r  = ['Avg Rating','% Positif×5','Panjang Teks/10','Share Terjual×5','Share Ulasan×5']
        fig_rad = go.Figure()
        for _,row in rad_agg.iterrows():
            vals = [row[m] for m in metrics_r]
            fig_rad.add_trace(go.Scatterpolar(
                r=vals+[vals[0]], theta=labels_r+[labels_r[0]],
                fill='toself', name=row['category'].title(),
                marker_color=CAT_CLR.get(row['category'],'#888'),
                opacity=0.7,
                hovertemplate="<b>%{theta}</b>: %{r:.2f}<extra></extra>"
            ))
        fig_rad.update_layout(**PLOTLY_THEME,
            title=dict(text="Radar Perbandingan Antar Kategori",font=dict(family='Plus Jakarta Sans',color='#0d1f14',size=14),x=0.02),
            polar=dict(
                bgcolor='rgba(0,0,0,0)',
                radialaxis=dict(visible=True,range=[0,5],gridcolor='#d4e4d9',linecolor='#d4e4d9',tickcolor='#b0ccba'),
                angularaxis=dict(gridcolor='#d4e4d9',linecolor='#d4e4d9')
            ),
            legend=_LG, height=420
        )
        st.plotly_chart(fig_rad, use_container_width=True, key="ch_radar")

    # ══════════════════════════════════════════════════════════
    # TAB 3: ANALISIS MENDALAM
    # ══════════════════════════════════════════════════════════
    with tab3:
        st.markdown('<div class="sec-head">🔬 Scatter Rating vs Terjual</div>', unsafe_allow_html=True)
        s1,s2 = st.columns([3,2])

        with s1:
            df_sc = apply_cf(df_base)
            scat = df_sc.groupby(['product_id','product_name','category']).agg(
                AvgRating=('rating','mean'),Sold=('sold_num','first'),Ulasan=('review_id','count')
            ).reset_index()
            fig_sc = px.scatter(
                scat, x='AvgRating', y='Sold', color='category', size='Ulasan',
                hover_name='product_name',
                hover_data={'AvgRating':':.2f','Sold':':,','Ulasan':':,','category':True,'product_id':False},
                title="Rating vs Jumlah Terjual per Produk",
                labels={'AvgRating':'Rata-rata Rating','Sold':'Jumlah Terjual'},
                color_discrete_map=CAT_CLR, opacity=0.72, size_max=30,
            )
            # Tambah trendline manual (tanpa statsmodels)
            _x = scat['AvgRating'].values; _y = scat['Sold'].values
            _coef = np.polyfit(_x, _y, 1)
            _xline = np.linspace(_x.min(), _x.max(), 100)
            fig_sc.add_trace(go.Scatter(
                x=_xline, y=np.polyval(_coef, _xline),
                mode='lines', name='Tren (OLS)',
                line=dict(color='#d94040', width=2, dash='dash'),
                showlegend=True
            ))
            apply_theme(fig_sc, xaxis=dict(range=[0.5,5.5]))
            st.plotly_chart(fig_sc, use_container_width=True, key="ch_sc")

        with s2:
            df_hm = apply_cf(df_base)
            hm = df_hm.groupby(['category','rating']).size().reset_index(name='N') \
                       .pivot(index='category',columns='rating',values='N').fillna(0)
            hm.index=[c.title() for c in hm.index]
            hm.columns=[f"★{c}" for c in hm.columns]
            fig_hm = px.imshow(
                hm.astype(int), title="Heatmap Kategori × Rating",
                color_continuous_scale=[[0,'#f0f9f4'],[0.4,'#a8d5b8'],[0.7,'#4db87a'],[1,'#1a7a45']],
                text_auto=True, aspect='auto',
            )
            fig_hm.update_traces(textfont=dict(color='#0d1f14',size=11))
            apply_theme(fig_hm,xaxis=dict(title=''),yaxis=dict(title=''),coloraxis_showscale=False)
            st.plotly_chart(fig_hm, use_container_width=True, key="ch_hm")

        # Linear Regression insight
        st.markdown('<div class="sec-head">📈 Regresi Linear: Rating → Penjualan</div>', unsafe_allow_html=True)
        df_lr = apply_cf(df_base)
        from numpy.polynomial import polynomial as P
        lr_agg = df_lr.groupby(['product_id']).agg(AvgRating=('rating','mean'),Sold=('sold_num','first')).reset_index()
        x = lr_agg['AvgRating'].values
        y = lr_agg['Sold'].values
        mask = (y<np.percentile(y,95))
        x2,y2 = x[mask],y[mask]
        coeff = np.polyfit(x2,y2,1)
        line_x = np.linspace(x2.min(),x2.max(),100)
        line_y = np.polyval(coeff,line_x)
        fig_lr = go.Figure()
        fig_lr.add_trace(go.Scatter(x=x2,y=y2,mode='markers',name='Produk',
            marker=dict(color='#2563a8',opacity=0.4,size=5)))
        fig_lr.add_trace(go.Scatter(x=line_x,y=line_y,mode='lines',name='Tren Regresi',
            line=dict(color='#1a7a45',width=2.5,dash='dash')))
        r2_val = 1 - np.sum((y2-np.polyval(coeff,x2))**2)/np.sum((y2-y2.mean())**2)
        apply_theme(fig_lr, title=f"Regresi Linear (R²={r2_val:.3f}) — Outlier >P95 dieksklusi",
            xaxis_title="Rata-rata Rating",yaxis_title="Jumlah Terjual")
        st.plotly_chart(fig_lr, use_container_width=True, key="ch_lr")

        slope_str = "meningkat" if coeff[0]>0 else "menurun"
        st.info(f"📌 Setiap kenaikan **1 bintang rating**, penjualan rata-rata {slope_str} sekitar **{abs(coeff[0]):,.0f} unit** (R²={r2_val:.3f})")

        # Violin
        st.markdown('<div class="sec-head">🎻 Distribusi Penjualan per Kategori</div>', unsafe_allow_html=True)
        df_vl = apply_cf(df_base)
        vl_data = df_vl[df_vl['sold_num']<df_vl['sold_num'].quantile(0.95)].copy()
        fig_vl = px.violin(
            vl_data, x='category', y='sold_num', color='category',
            box=True, points=False,
            color_discrete_map=CAT_CLR,
            title="Distribusi Penjualan per Kategori (Outlier >P95 dieksklusi)",
            labels={'sold_num':'Terjual','category':''}
        )
        apply_theme(fig_vl, showlegend=False)
        st.plotly_chart(fig_vl, use_container_width=True, key="ch_vl")

    # ══════════════════════════════════════════════════════════
    # TAB 4: KUALITAS TEKS
    # ══════════════════════════════════════════════════════════
    with tab4:
        st.markdown('<div class="sec-head">📝 Kualitas & Konten Ulasan</div>', unsafe_allow_html=True)
        b1,b2 = st.columns(2)
        with b1:
            df_bx = apply_cf(df_base)
            fig_bx = px.box(df_bx,x='sentimen',y='review_len',color='sentimen',
                title="Panjang Ulasan per Sentimen",
                labels={'review_len':'Karakter','sentimen':''},
                color_discrete_map=SENT_CLR,
                category_orders={'sentimen':['Positif','Netral','Negatif']},points=False)
            fig_bx.update_traces(line=dict(width=2))
            apply_theme(fig_bx,showlegend=False)
            st.plotly_chart(fig_bx, use_container_width=True, key="ch_bx")
        with b2:
            df_gr = apply_cf(df_base)
            gr = df_gr.groupby(['category','sentimen']).agg(AvgRating=('rating','mean'),N=('review_id','count')).reset_index()
            fig_gr = px.bar(gr,x='category',y='AvgRating',color='sentimen',barmode='group',
                title="Avg Rating per Kategori & Sentimen",
                labels={'AvgRating':'Avg Rating','category':'','sentimen':'Sentimen'},
                color_discrete_map=SENT_CLR,
                category_orders={'sentimen':['Positif','Netral','Negatif']},text_auto='.2f')
            fig_gr.update_traces(textfont=dict(size=9,color='#0d1f14'),textposition='outside')
            apply_theme(fig_gr,yaxis=dict(range=[0,6.2]))
            st.plotly_chart(fig_gr, use_container_width=True, key="ch_gr")

        # Word count histogram
        st.markdown('<div class="sec-head">📊 Distribusi Panjang Kata Ulasan</div>', unsafe_allow_html=True)
        df_wc = apply_cf(df_base)
        df_wc2 = df_wc[df_wc['word_count']<=100]
        fig_wc = px.histogram(df_wc2, x='word_count', color='sentimen', nbins=50, opacity=0.75,
            color_discrete_map=SENT_CLR, barmode='overlay',
            title="Distribusi Jumlah Kata per Ulasan (≤100 kata)",
            labels={'word_count':'Jumlah Kata','sentimen':'Sentimen'})
        apply_theme(fig_wc)
        st.plotly_chart(fig_wc, use_container_width=True, key="ch_wchist")

        # Top keywords
        st.markdown('<div class="sec-head">🔤 Top Keywords per Sentimen</div>', unsafe_allow_html=True)
        kw_c1,kw_c2,kw_c3 = st.columns(3)
        df_kw = apply_cf(df_base)
        for col_kw, sent_kw, clr_kw in [(kw_c1,'Positif','#1a7a45'),(kw_c2,'Netral','#c8820a'),(kw_c3,'Negatif','#d94040')]:
            with col_kw:
                texts = df_kw[df_kw['sentimen']==sent_kw]['text']
                kws = get_top_keywords(texts, n=20)
                if kws:
                    kw_df = pd.DataFrame(kws, columns=['kata','frekuensi']).sort_values('frekuensi',ascending=True)
                    fig_kw = go.Figure(go.Bar(
                        y=kw_df['kata'], x=kw_df['frekuensi'], orientation='h',
                        marker_color=clr_kw, opacity=0.85,
                        hovertemplate="<b>%{y}</b>: %{x:,}×<extra></extra>"
                    ))
                    apply_theme(fig_kw, title=f"Top Kata — {sent_kw}", showlegend=False)
                    fig_kw.update_layout(height=380)
                    st.plotly_chart(fig_kw, use_container_width=True, key=f"kw_{sent_kw}")

        # Sunburst
        st.markdown('<div class="sec-head">☀️ Sunburst: Kategori → Sentimen → Rating</div>', unsafe_allow_html=True)
        df_sun = apply_cf(df_base)
        sun = df_sun.groupby(['category','sentimen','rating']).agg(N=('review_id','count')).reset_index()
        sun['cat_t'] = sun['category'].str.title()
        sun['rat_t'] = sun['rating'].apply(lambda r: f"★{int(r)}")
        fig_sun = px.sunburst(
            sun, path=['cat_t','sentimen','rat_t'], values='N',
            color='sentimen', color_discrete_map=SENT_CLR,
            title="Sunburst: Kategori → Sentimen → Rating",
            hover_data={'N':True}
        )
        fig_sun.update_traces(textinfo='label+percent parent',
            hovertemplate="<b>%{label}</b><br>%{value:,} ulasan (%{percentParent:.1%})<extra></extra>")
        apply_theme(fig_sun)
        st.plotly_chart(fig_sun, use_container_width=True, key="ch_sun")

    # ══════════════════════════════════════════════════════════
    # TAB 5: PER KOMENTAR
    # ══════════════════════════════════════════════════════════
    with tab5:
        st.markdown('<div class="sec-head">💬 Ulasan per Komentar</div>', unsafe_allow_html=True)
        fc1,fc2,fc3,fc4 = st.columns([1.5,1.5,1.5,3])
        with fc1: cmt_s = st.selectbox("Sentimen",["Semua","Positif","Netral","Negatif"],key="cmt_s")
        with fc2: cmt_c = st.selectbox("Kategori",["Semua"]+sorted(df_base['category'].unique().tolist()),key="cmt_c")
        with fc3: cmt_so= st.selectbox("Urutkan",["Rating Tertinggi","Rating Terendah","Terpanjang","Terpendek"],key="cmt_so")
        with fc4: cmt_kw= st.text_input("Cari kata",placeholder="Ketik keyword…",key="cmt_kw",label_visibility="collapsed")

        df_cmt = apply_cf(df_base)
        if cmt_s!="Semua": df_cmt=df_cmt[df_cmt['sentimen']==cmt_s]
        if cmt_c!="Semua": df_cmt=df_cmt[df_cmt['category']==cmt_c]
        if cmt_kw.strip(): df_cmt=df_cmt[df_cmt['text'].fillna('').str.contains(cmt_kw.strip(),case=False,na=False)]
        so_map={"Rating Tertinggi":("rating",False),"Rating Terendah":("rating",True),"Terpanjang":("review_len",False),"Terpendek":("review_len",True)}
        sc2,asc2=so_map[cmt_so]
        df_cmt=df_cmt.sort_values(sc2,ascending=asc2).reset_index(drop=True)

        total_cmt=len(df_cmt); display_n=min(100,total_cmt)
        st.caption(f"Menampilkan {display_n:,} dari {total_cmt:,} ulasan")

        page_size=20; total_pages=max(1,(display_n-1)//page_size+1)
        if 'cmt_pg' not in st.session_state: st.session_state.cmt_pg=1
        st.session_state.cmt_pg=min(st.session_state.cmt_pg,total_pages)

        pg1,pg2,pg3=st.columns([1,2,1])
        with pg1:
            if st.button("← Prev",key="cprev",disabled=st.session_state.cmt_pg<=1):
                st.session_state.cmt_pg-=1; st.rerun()
        with pg2:
            st.markdown(f"<div style='text-align:center;color:#4a6b55;padding-top:8px;font-size:.85rem'>Halaman {st.session_state.cmt_pg}/{total_pages}</div>",unsafe_allow_html=True)
        with pg3:
            if st.button("Next →",key="cnext",disabled=st.session_state.cmt_pg>=total_pages):
                st.session_state.cmt_pg+=1; st.rerun()

        start_=(st.session_state.cmt_pg-1)*page_size
        end_=min(start_+page_size,display_n)
        df_page=df_cmt.iloc[start_:end_]

        for _,row in df_page.iterrows():
            rv2=int(row['rating']) if pd.notna(row['rating']) else 0
            sv2=str(row.get('sentimen',''))
            cat2=str(row.get('category','')).title()
            sh2=str(row.get('shop_name','–'))
            pn2=str(row.get('product_name',''))
            tx2=str(row.get('text','')).strip()
            rl2=int(row.get('review_len',0))
            sc_=SENT_CLR.get(sv2,'#888')
            rc_=RAT_CLR.get(rv2,'#c8820a')
            stars2='★'*rv2+'☆'*(5-rv2)
            dt2=tx2
            if cmt_kw.strip():
                kw_esc=re.escape(cmt_kw.strip())
                dt2=re.sub(f'({kw_esc})',r'<mark style="background:#e6f4ec;color:#1a7a45;border-radius:3px;padding:0 2px">\1</mark>',dt2,flags=re.IGNORECASE)
            st.markdown(f"""
            <div class="cmt-card" style="border-left:3px solid {sc_}">
                <div style="display:flex;gap:10px;align-items:center;margin-bottom:8px;flex-wrap:wrap">
                    <span style="color:{rc_};font-size:14px;letter-spacing:1px">{stars2}</span>
                    <span style="background:{sc_}22;color:{sc_};padding:2px 10px;border-radius:20px;font-size:11px;font-weight:700">{sv2}</span>
                    <span style="background:#e8efe9;color:#4a6b55;padding:2px 10px;border-radius:20px;font-size:11px">{cat2}</span>
                    <span style="color:#8aab95;font-size:11px">🏪 {sh2}</span>
                    <span style="color:#8aab95;font-size:11px;margin-left:auto">{rl2} karakter</span>
                </div>
                <p style="color:#0d1f14;font-size:13.5px;line-height:1.65;margin:0 0 8px">{dt2}</p>
                <p style="color:#8aab95;font-size:11px;margin:0;font-style:italic">{pn2[:80]}{'…' if len(pn2)>80 else ''}</p>
            </div>""", unsafe_allow_html=True)

    # ── GLOBAL DATA TABLE ─────────────────────────────────────
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    with st.expander("📋 Data Table (500 baris teratas — sesuai filter)", expanded=False):
        df_tbl=apply_cf(df_base)
        cols=['review_id','text','rating','sentimen','category','product_name','sold','shop_name','word_count']
        tbl_cols=[c for c in cols if c in df_tbl.columns]
        df_show=df_tbl[tbl_cols].head(500).copy()
        hdr="".join(f"<th style='padding:8px 14px;text-align:left;font-size:11px;letter-spacing:.5px;text-transform:uppercase;white-space:nowrap;color:#4a6b55'>{c}</th>" for c in tbl_cols)
        rows_html=""
        for i,(_,row) in enumerate(df_show.iterrows()):
            bg="#f0f4f1" if i%2==0 else "#ffffff"
            cells=""
            for c in tbl_cols:
                val=row[c]; color="#0d1f14"
                if c=='sentimen': color=SENT_CLR.get(str(val),'#0d1f14')
                elif c=='rating': color=RAT_CLR.get(int(val) if str(val).isdigit() else 0,'#0d1f14')
                cells+=f'<td style="padding:7px 14px;color:{color};font-size:12px;max-width:280px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">{val}</td>'
            rows_html+=f'<tr style="background:{bg}">{cells}</tr>'
        st.markdown(f"""
        <div style="overflow-x:auto;overflow-y:auto;max-height:380px;border-radius:12px;border:1px solid #d4e4d9">
        <table style="width:100%;border-collapse:collapse;font-family:'Plus Jakarta Sans',sans-serif;font-size:.82rem;background:#ffffff">
            <thead><tr style="background:#e8efe9;position:sticky;top:0;z-index:10">{hdr}</tr></thead>
            <tbody>{rows_html}</tbody>
        </table></div>""", unsafe_allow_html=True)
        st.caption(f"Menampilkan {min(500,len(df_tbl)):,} dari {len(df_tbl):,} baris")