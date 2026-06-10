# ============================================================
# Dashboard BI – Ulasan Produk Tokopedia 2019
# Dark Mode Premium | Cross-filtering | Animated UI
# + Per-Comment View
# ============================================================
import streamlit as st
import pandas as pd
import os
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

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
# 2. CUSTOM CSS – Dark Premium Theme
# ============================================================
st.markdown("""
<style>
/* === IMPORT FONTS === */
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* === ROOT VARIABLES === */
:root {
    --bg-primary: #0a0f0d;
    --bg-card: #111a15;
    --bg-card-hover: #162017;
    --bg-surface: #0d1610;
    --accent: #00d46a;
    --accent-dim: #00d46a22;
    --accent-mid: #00d46a55;
    --accent-glow: 0 0 24px #00d46a44;
    --text-primary: #e8f5ec;
    --text-secondary: #7a9e85;
    --text-muted: #3d5945;
    --border: #1a2e20;
    --border-accent: #00d46a33;
    --red: #ff4757;
    --yellow: #ffd32a;
    --blue: #3d9cf5;
    --purple: #a55eea;
    --orange: #ff6b35;
}

/* === GLOBAL === */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg-primary) !important;
    color: var(--text-primary) !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stSidebar"] {
    background: var(--bg-surface) !important;
    border-right: 1px solid var(--border) !important;
}

[data-testid="stSidebar"] * {
    color: var(--text-primary) !important;
}

/* === HEADER === */
.dash-header {
    background: linear-gradient(135deg, #0a1f12 0%, #0d2b18 50%, #0a1f12 100%);
    border: 1px solid var(--border-accent);
    border-radius: 16px;
    padding: 32px 40px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}

.dash-header::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 200px; height: 200px;
    background: radial-gradient(circle, #00d46a22 0%, transparent 70%);
    border-radius: 50%;
}

.dash-header::after {
    content: '';
    position: absolute;
    bottom: -40px; left: 40%;
    width: 300px; height: 150px;
    background: radial-gradient(ellipse, #00d46a11 0%, transparent 70%);
}

.dash-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.4rem;
    font-weight: 800;
    color: var(--text-primary);
    margin: 0;
    letter-spacing: -0.5px;
    line-height: 1.1;
}

.dash-title span {
    color: var(--accent);
}

.dash-subtitle {
    color: var(--text-secondary);
    font-size: 0.95rem;
    margin-top: 6px;
    font-weight: 300;
}

/* === KPI CARDS === */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 12px;
    margin-bottom: 24px;
}

.kpi-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 20px 22px;
    position: relative;
    overflow: hidden;
    transition: border-color 0.3s, transform 0.2s;
    cursor: default;
}

.kpi-card:hover {
    border-color: var(--border-accent);
    transform: translateY(-2px);
}

.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--accent), transparent);
    opacity: 0.6;
}

.kpi-icon {
    font-size: 1.3rem;
    margin-bottom: 10px;
    display: block;
}

.kpi-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.85rem;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1;
    margin-bottom: 4px;
}

.kpi-value.green { color: var(--accent); }
.kpi-value.red { color: var(--red); }
.kpi-value.yellow { color: var(--yellow); }

.kpi-label {
    color: var(--text-secondary);
    font-size: 0.78rem;
    font-weight: 400;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}

.kpi-delta {
    font-size: 0.72rem;
    margin-top: 6px;
    padding: 2px 8px;
    border-radius: 20px;
    display: inline-block;
}

.kpi-delta.pos { background: #00d46a18; color: var(--accent); }
.kpi-delta.neg { background: #ff475718; color: var(--red); }

/* === SECTION HEADER === */
.section-header {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -0.2px;
    display: flex;
    align-items: center;
    gap: 8px;
    margin: 20px 0 12px;
}

.section-header::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, var(--border-accent), transparent);
}

/* === CHART CONTAINER === */
.chart-wrap {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 4px;
    margin-bottom: 12px;
    transition: border-color 0.3s;
}

.chart-wrap:hover {
    border-color: var(--border-accent);
}

/* === CROSSFILTER BADGE === */
.cf-badges {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 12px;
}

.cf-badge {
    background: var(--accent-dim);
    border: 1px solid var(--accent-mid);
    color: var(--accent);
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    font-family: 'DM Sans', sans-serif;
    display: inline-flex;
    align-items: center;
    gap: 4px;
}

/* === DIVIDER === */
.fancy-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border-accent), transparent);
    margin: 24px 0;
}

/* === DATA TABLE – Full Dark Mode === */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
    background: #000000 !important;
}

[data-testid="stDataFrame"] > div {
    background: #000000 !important;
}

[data-testid="stDataFrame"] canvas {
    filter: invert(1) hue-rotate(180deg) !important;
    border-radius: 8px;
}

[data-testid="stExpander"] > div:last-child {
    background: #000000 !important;
    border: 1px solid #1a2e20 !important;
    border-top: none !important;
    border-radius: 0 0 12px 12px !important;
}

[data-testid="stExpander"] summary {
    background: #0a0f0d !important;
    border: 1px solid #1a2e20 !important;
    border-radius: 12px !important;
    color: #e8f5ec !important;
}

[data-testid="stExpander"] summary:hover {
    border-color: #00d46a33 !important;
    background: #111a15 !important;
}

[data-testid="stCaptionContainer"] {
    color: #3d5945 !important;
}

/* === HIDE STREAMLIT CHROME === */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

/* === SIDEBAR === */
.sidebar-brand {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--accent) !important;
    padding: 0 0 12px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 16px;
}

/* === RADIO & SELECT override === */
[data-testid="stRadio"] label,
[data-testid="stSelectbox"] label {
    color: var(--text-secondary) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
}

[data-testid="stButton"] button {
    background: var(--accent-dim) !important;
    border: 1px solid var(--accent-mid) !important;
    color: var(--accent) !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    transition: all 0.2s !important;
}

[data-testid="stButton"] button:hover {
    background: var(--accent-mid) !important;
    box-shadow: var(--accent-glow) !important;
}

/* Plotly charts background */
.js-plotly-plot .plotly .bg {
    fill: transparent !important;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. PLOTLY DARK THEME
# ============================================================
_LEGEND_DEFAULT = dict(bgcolor='rgba(17,26,21,0.8)', bordercolor='#1a2e20', borderwidth=1, font=dict(color='#7a9e85'))
_XAXIS_DEFAULT  = dict(gridcolor='#1a2e20', linecolor='#1a2e20', tickcolor='#3d5945', zerolinecolor='#1a2e20')
_YAXIS_DEFAULT  = dict(gridcolor='#1a2e20', linecolor='#1a2e20', tickcolor='#3d5945', zerolinecolor='#1a2e20')

PLOTLY_THEME = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(family='DM Sans', color='#7a9e85', size=12),
    colorway=['#00d46a', '#3d9cf5', '#ffd32a', '#ff6b35', '#a55eea', '#ff4757'],
    hoverlabel=dict(bgcolor='#111a15', bordercolor='rgba(0,212,106,0.2)', font=dict(color='#e8f5ec', family='DM Sans')),
    margin=dict(l=16, r=16, t=44, b=16),
)

def apply_theme(fig, title=None, **kwargs):
    title_val = dict(
        text=title,
        font=dict(family='Syne', color='#e8f5ec', size=14),
        x=0.02, xanchor='left'
    ) if title else dict(font=dict(family='Syne', color='#e8f5ec', size=14), x=0.02, xanchor='left')
    legend_val = {**_LEGEND_DEFAULT, **kwargs.pop('legend', {})}
    xaxis_val  = {**_XAXIS_DEFAULT,  **kwargs.pop('xaxis',  {})}
    yaxis_val  = {**_YAXIS_DEFAULT,  **kwargs.pop('yaxis',  {})}
    fig.update_layout(
        **PLOTLY_THEME,
        title=title_val,
        legend=legend_val,
        xaxis=xaxis_val,
        yaxis=yaxis_val,
        **kwargs
    )

CATEGORY_COLORS = {
    'elektronik': '#3d9cf5',
    'fashion':    '#a55eea',
    'olahraga':   '#00d46a',
    'handphone':  '#ffd32a',
    'pertukangan':'#ff6b35',
}

SENTIMENT_COLORS = {'Positif': '#00d46a', 'Netral': '#ffd32a', 'Negatif': '#ff4757'}
RATING_COLORS = {1: '#ff4757', 2: '#ff6b35', 3: '#ffd32a', 4: '#a3d977', 5: '#00d46a'}

# ============================================================
# 4. HELPERS
# ============================================================
def parse_sold(s):
    s = str(s).strip().lower().replace(',', '.')
    if 'jt' in s:
        return int(float(s.replace('jt', '')) * 1_000_000)
    elif 'rb' in s:
        return int(float(s.replace('rb', '')) * 1_000)
    else:
        try: return int(float(s))
        except: return 0

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df = df.rename(columns={'Unnamed: 0': 'review_id'})
    df['sold_num'] = df['sold'].apply(parse_sold)
    df['review_len'] = df['text'].fillna('').str.len()
    df['sentimen'] = df['rating'].apply(lambda r: 'Positif' if r >= 4 else ('Netral' if r == 3 else 'Negatif'))
    df['shop_name'] = df['product_url'].str.extract(r'tokopedia\.com/([^/]+)/')
    df['rating_label'] = df['rating'].apply(lambda r: f"{'⭐' * r}")
    return df

def get_click_value(event_data, key_field='x'):
    if event_data and event_data.get('selection') and event_data['selection'].get('points'):
        point = event_data['selection']['points'][0]
        return point.get(key_field) or point.get('label') or point.get('location')
    return None

def apply_crossfilters(df, exclude=None):
    exclude = exclude or []
    filtered = df.copy()
    mapping = {
        'category': ('cf_category', 'category'),
        'rating':   ('cf_rating',   'rating'),
        'sentimen': ('cf_sentimen', 'sentimen'),
    }
    for col, (state_key, df_col) in mapping.items():
        if col in exclude:
            continue
        val = st.session_state.get(state_key)
        if val is not None and df_col in filtered.columns:
            filtered = filtered[filtered[df_col] == val]
    return filtered

def reset_crossfilters():
    for key in ['cf_category', 'cf_rating', 'cf_sentimen']:
        st.session_state[key] = None

def fmt_num(n):
    if n >= 1_000_000: return f"{n/1_000_000:.1f}jt"
    elif n >= 1_000: return f"{n/1_000:.1f}rb"
    return str(int(n))

# ============================================================
# 5. SESSION STATE
# ============================================================
defaults = {
    'data_loaded': False, 'df': None,
    'cf_category': None, 'cf_rating': None, 'cf_sentimen': None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ============================================================
# HALAMAN 1: UPLOAD
# ============================================================
if not st.session_state.data_loaded:
    st.markdown("""
    <div class="dash-header" style="text-align:center; padding: 60px 40px;">
        <p class="dash-title" style="text-align:center">Tokopedia <span>Analytics</span></p>
        <p class="dash-subtitle" style="text-align:center; margin-top:10px">
            Product Reviews Intelligence Dashboard · 2019
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_a, col_b, col_c = st.columns([1, 2, 1])
    with col_b:
        uploaded_file = st.file_uploader("Unggah file CSV ulasan Tokopedia", type=['csv'])
        if uploaded_file:
            if st.button("🚀 Muat Dashboard", use_container_width=True):
                os.makedirs("data", exist_ok=True)
                path = os.path.join("data", uploaded_file.name)
                with open(path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                with st.spinner("Memproses data..."):
                    df = load_data(path)
                    st.session_state.df = df
                    st.session_state.data_loaded = True
                    st.rerun()

# ============================================================
# HALAMAN 2: DASHBOARD UTAMA
# ============================================================
else:
    df_raw = st.session_state.df

    # ─── SIDEBAR ───────────────────────────────────────────
    st.sidebar.markdown('<div class="sidebar-brand">🟢 Tokopedia Analytics</div>', unsafe_allow_html=True)

    if st.sidebar.button("📂 Ganti Dataset"):
        st.session_state.data_loaded = False
        st.session_state.df = None
        reset_crossfilters()
        st.rerun()

    st.sidebar.markdown("### Filter")

    df_slicer = df_raw.copy()

    all_cat = sorted(df_slicer['category'].unique())
    sel_cat = st.sidebar.multiselect("Kategori", options=all_cat, default=all_cat)
    df_slicer = df_slicer[df_slicer['category'].isin(sel_cat)]

    all_rat = sorted(df_slicer['rating'].unique())
    sel_rat = st.sidebar.multiselect("Rating Bintang", options=all_rat, default=all_rat)
    df_slicer = df_slicer[df_slicer['rating'].isin(sel_rat)]

    sel_sent = st.sidebar.multiselect(
        "Sentimen", options=['Positif', 'Netral', 'Negatif'],
        default=['Positif', 'Netral', 'Negatif']
    )
    df_slicer = df_slicer[df_slicer['sentimen'].isin(sel_sent)]

    min_s, max_s = int(df_slicer['sold_num'].min()), int(df_slicer['sold_num'].max())
    sold_range = st.sidebar.slider("Rentang Terjual", min_s, max_s, (min_s, max_s))
    df_slicer = df_slicer[(df_slicer['sold_num'] >= sold_range[0]) & (df_slicer['sold_num'] <= sold_range[1])]

    st.sidebar.markdown("---")
    cf_aktif = any(st.session_state.get(k) for k in ['cf_category', 'cf_rating', 'cf_sentimen'])
    if cf_aktif:
        if st.sidebar.button("✕ Reset Cross-Filter"):
            reset_crossfilters()
            st.rerun()

    df_base = df_slicer.copy()

    # ─── HEADER ────────────────────────────────────────────
    st.markdown("""
    <div class="dash-header">
        <p class="dash-title">Tokopedia <span>Analytics</span></p>
        <p class="dash-subtitle">Product Reviews Intelligence · 40,607 ulasan · 5 kategori · 2019</p>
    </div>
    """, unsafe_allow_html=True)

    # ─── CROSS-FILTER BADGES ───────────────────────────────
    labels_map = {'cf_category': 'Kategori', 'cf_rating': 'Rating', 'cf_sentimen': 'Sentimen'}
    aktif = {k: v for k, v in labels_map.items() if st.session_state.get(k) is not None}
    if aktif:
        badges = "".join(
            f'<span class="cf-badge">✦ {label}: {st.session_state[k]}</span>'
            for k, label in aktif.items()
        )
        st.markdown(f'<div class="cf-badges">{badges}</div>', unsafe_allow_html=True)
        st.caption("Klik elemen yang sama untuk toggle off · Gunakan tombol sidebar untuk reset semua")

    # ─── KPI ───────────────────────────────────────────────
    df_kpi = apply_crossfilters(df_base)

    total_reviews = len(df_kpi)
    total_products = df_kpi['product_id'].nunique()
    avg_rating = df_kpi['rating'].mean()
    total_sold = df_kpi['sold_num'].sum()
    pct_pos = (df_kpi['sentimen'] == 'Positif').mean() * 100
    pct_neg = (df_kpi['sentimen'] == 'Negatif').mean() * 100

    st.markdown(f"""
    <div class="kpi-grid">
        <div class="kpi-card">
            <span class="kpi-icon">💬</span>
            <div class="kpi-value">{total_reviews:,}</div>
            <div class="kpi-label">Total Ulasan</div>
            <span class="kpi-delta pos">↑ dataset 2019</span>
        </div>
        <div class="kpi-card">
            <span class="kpi-icon">📦</span>
            <div class="kpi-value">{total_products:,}</div>
            <div class="kpi-label">Produk Unik</div>
        </div>
        <div class="kpi-card">
            <span class="kpi-icon">⭐</span>
            <div class="kpi-value yellow">{avg_rating:.2f}</div>
            <div class="kpi-label">Rata-rata Rating</div>
            <span class="kpi-delta pos">dari 5.0</span>
        </div>
        <div class="kpi-card">
            <span class="kpi-icon">🛒</span>
            <div class="kpi-value green">{fmt_num(total_sold)}</div>
            <div class="kpi-label">Total Terjual</div>
        </div>
        <div class="kpi-card">
            <span class="kpi-icon">✅</span>
            <div class="kpi-value green">{pct_pos:.1f}%</div>
            <div class="kpi-label">Ulasan Positif</div>
            <span class="kpi-delta neg">🔴 {pct_neg:.1f}% negatif</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ─── SECTION 1: Distribusi Utama ──────────────────────
    st.markdown('<div class="section-header">📊 Distribusi Ulasan & Sentimen</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns([2, 1.5, 1.5])

    with c1:
        df_c1 = apply_crossfilters(df_base, exclude=['category'])
        kat = (
            df_c1.groupby('category')
            .agg(Ulasan=('review_id', 'count'), AvgRating=('rating', 'mean'), Terjual=('sold_num', 'sum'))
            .reset_index().sort_values('Ulasan', ascending=True)
        )
        sel_c = st.session_state.cf_category

        bars = []
        for _, row in kat.iterrows():
            op = 1.0 if (sel_c is None or row['category'] == sel_c) else 0.25
            bars.append(go.Bar(
                y=[row['category'].title()],
                x=[row['Ulasan']],
                orientation='h',
                name=row['category'].title(),
                marker_color=CATEGORY_COLORS.get(row['category'], '#888'),
                opacity=op,
                customdata=[[row['AvgRating'], row['Terjual']]],
                hovertemplate="<b>%{y}</b><br>Ulasan: <b>%{x:,}</b><br>⭐ Avg: <b>%{customdata[0]:.2f}</b><br>Terjual: <b>%{customdata[1]:,}</b><extra></extra>",
            ))

        fig1 = go.Figure(bars)
        apply_theme(fig1, title="Ulasan per Kategori", showlegend=False, barmode='overlay')
        e1 = st.plotly_chart(fig1, use_container_width=True, on_select="rerun", key="ch_cat")
        cv = get_click_value(e1, 'y')
        if cv:
            raw_val = cv.lower()
            matched = next((c for c in df_base['category'].unique() if c.lower() == raw_val), raw_val)
            st.session_state.cf_category = None if st.session_state.cf_category == matched else matched
            st.rerun()

    with c2:
        df_c2 = apply_crossfilters(df_base, exclude=['sentimen'])
        sent = df_c2.groupby('sentimen').agg(N=('review_id', 'count')).reset_index()
        sel_s = st.session_state.cf_sentimen
        pull = [0.12 if (sel_s and r['sentimen'] == sel_s) else 0 for _, r in sent.iterrows()]

        fig2 = go.Figure(go.Pie(
            labels=sent['sentimen'], values=sent['N'],
            hole=0.55, pull=pull,
            marker_colors=[SENTIMENT_COLORS.get(s, '#888') for s in sent['sentimen']],
            hovertemplate="<b>%{label}</b><br>Jumlah: <b>%{value:,}</b><br>%{percent}<extra></extra>",
            textinfo='label+percent', textfont_size=11,
        ))
        apply_theme(fig2, title="Sentimen Ulasan",
                    annotations=[dict(text=f"<b>{len(df_c2):,}</b><br><span style='font-size:9px'>total</span>",
                                      x=0.5, y=0.5, showarrow=False, font=dict(size=14, color='#e8f5ec'))])
        e2 = st.plotly_chart(fig2, use_container_width=True, on_select="rerun", key="ch_sent")
        sv = get_click_value(e2, 'label')
        if sv:
            st.session_state.cf_sentimen = None if st.session_state.cf_sentimen == sv else sv
            st.rerun()

    with c3:
        df_c3 = apply_crossfilters(df_base, exclude=['rating'])
        rat_d = df_c3.groupby('rating').agg(N=('review_id', 'count')).reset_index()
        sel_r = st.session_state.cf_rating
        pull_r = [0.12 if (sel_r and r['rating'] == sel_r) else 0 for _, r in rat_d.iterrows()]

        fig3 = go.Figure(go.Pie(
            labels=[f"★ {int(r)}" for r in rat_d['rating']], values=rat_d['N'],
            hole=0.55, pull=pull_r,
            marker_colors=[RATING_COLORS.get(int(r), '#888') for r in rat_d['rating']],
            hovertemplate="<b>%{label}</b><br>%{value:,} ulasan<br>%{percent}<extra></extra>",
            textinfo='label+percent', textfont_size=11,
        ))
        avg_r = df_c3['rating'].mean()
        apply_theme(fig3, title="Distribusi Rating",
                    annotations=[dict(text=f"<b>⭐{avg_r:.1f}</b><br><span style='font-size:9px'>avg</span>",
                                      x=0.5, y=0.5, showarrow=False, font=dict(size=14, color='#e8f5ec'))])
        e3 = st.plotly_chart(fig3, use_container_width=True, on_select="rerun", key="ch_rat")
        rv = get_click_value(e3, 'label')
        if rv:
            try:
                rn = int(rv.replace('★', '').strip())
                st.session_state.cf_rating = None if st.session_state.cf_rating == rn else rn
                st.rerun()
            except: pass

    # ─── SECTION 2: Top Produk & Toko ─────────────────────
    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">🏆 Top Performers</div>', unsafe_allow_html=True)

    col_sort, _, _ = st.columns([1.5, 3, 3])
    with col_sort:
        metric_opt = st.selectbox(
            "Urutkan berdasarkan",
            ["Jumlah Ulasan", "Total Terjual", "Rata-rata Rating"],
            label_visibility="collapsed"
        )

    t1, t2 = st.columns(2)

    sort_map = {"Jumlah Ulasan": "Ulasan", "Total Terjual": "Terjual", "Rata-rata Rating": "AvgRating"}
    sort_col = sort_map[metric_opt]

    with t1:
        df_tp = apply_crossfilters(df_base)
        prod = (
            df_tp.groupby(['product_name', 'category'])
            .agg(Ulasan=('review_id', 'count'), Terjual=('sold_num', 'sum'), AvgRating=('rating', 'mean'))
            .reset_index()
        )
        top10 = prod.sort_values(sort_col, ascending=False).head(10)
        top10['label'] = top10['product_name'].str[:42] + '…'
        top10 = top10.sort_values(sort_col, ascending=True)

        bars_prod = []
        for cat in top10['category'].unique():
            sub = top10[top10['category'] == cat]
            bars_prod.append(go.Bar(
                y=sub['label'], x=sub[sort_col], orientation='h',
                name=cat.title(),
                marker_color=CATEGORY_COLORS.get(cat, '#888'),
                customdata=sub[['Ulasan', 'Terjual', 'AvgRating']].values,
                hovertemplate="<b>%{y}</b><br>Ulasan: <b>%{customdata[0]:,}</b><br>Terjual: <b>%{customdata[1]:,}</b><br>⭐ <b>%{customdata[2]:.2f}</b><extra></extra>",
            ))
        fig_top = go.Figure(bars_prod)
        apply_theme(fig_top, title="Top 10 Produk", barmode='stack', showlegend=True,
                    xaxis_title=metric_opt, yaxis_title="",
                    legend=dict(orientation='h', y=-0.15, font=dict(size=10)))
        st.plotly_chart(fig_top, use_container_width=True, key="ch_top_prod")

    with t2:
        df_ts = apply_crossfilters(df_base)
        shop = (
            df_ts.groupby('shop_name')
            .agg(Ulasan=('review_id', 'count'), Terjual=('sold_num', 'sum'), AvgRating=('rating', 'mean'), Produk=('product_id', 'nunique'))
            .reset_index().sort_values(sort_col, ascending=False).head(10)
            .sort_values(sort_col, ascending=True)
        )
        fig_shop = go.Figure(go.Bar(
            y=shop['shop_name'], x=shop[sort_col], orientation='h',
            marker=dict(
                color=shop[sort_col],
                colorscale=[[0, '#1a2e20'], [0.5, '#00a050'], [1, '#00d46a']],
                showscale=False,
            ),
            customdata=shop[['Ulasan', 'Terjual', 'AvgRating', 'Produk']].values,
            hovertemplate="<b>%{y}</b><br>Ulasan: <b>%{customdata[0]:,}</b><br>Terjual: <b>%{customdata[1]:,}</b><br>⭐ <b>%{customdata[2]:.2f}</b><br>Produk: <b>%{customdata[3]:,}</b><extra></extra>",
        ))
        apply_theme(fig_shop, title="Top 10 Toko", xaxis_title=metric_opt, yaxis_title="")
        st.plotly_chart(fig_shop, use_container_width=True, key="ch_top_shop")

    # ─── SECTION 3: Scatter & Heatmap ─────────────────────
    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">🔬 Analisis Mendalam</div>', unsafe_allow_html=True)

    s1, s2 = st.columns([3, 2])

    with s1:
        df_sc = apply_crossfilters(df_base)
        scat = (
            df_sc.groupby(['product_id', 'product_name', 'category'])
            .agg(AvgRating=('rating', 'mean'), Sold=('sold_num', 'first'), Ulasan=('review_id', 'count'))
            .reset_index()
        )
        fig_sc = px.scatter(
            scat, x='AvgRating', y='Sold', color='category', size='Ulasan',
            hover_name='product_name',
            hover_data={'AvgRating': ':.2f', 'Sold': ':,', 'Ulasan': ':,', 'category': True, 'product_id': False},
            title="Rating vs Jumlah Terjual per Produk",
            labels={'AvgRating': 'Rata-rata Rating', 'Sold': 'Jumlah Terjual'},
            color_discrete_map=CATEGORY_COLORS,
            opacity=0.75, size_max=28,
        )
        apply_theme(fig_sc, xaxis=dict(range=[0.5, 5.5]))
        st.plotly_chart(fig_sc, use_container_width=True, key="ch_scatter")

    with s2:
        df_hm = apply_crossfilters(df_base)
        hm_data = (
            df_hm.groupby(['category', 'rating'])
            .size().reset_index(name='N')
            .pivot(index='category', columns='rating', values='N').fillna(0)
        )
        hm_data.index = [c.title() for c in hm_data.index]
        hm_data.columns = [f"★{c}" for c in hm_data.columns]

        fig_hm = px.imshow(
            hm_data.astype(int),
            title="Kategori × Rating",
            color_continuous_scale=[[0, '#0a1f12'], [0.3, '#00521e'], [0.7, '#00a050'], [1, '#00d46a']],
            text_auto=True, aspect='auto',
        )
        fig_hm.update_traces(textfont=dict(color='#e8f5ec', size=11))
        apply_theme(fig_hm, xaxis=dict(title=''), yaxis=dict(title=''), coloraxis_showscale=False)
        st.plotly_chart(fig_hm, use_container_width=True, key="ch_hm")

    # ─── SECTION 4: Kualitas Ulasan ────────────────────────
    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">📝 Kualitas Ulasan</div>', unsafe_allow_html=True)

    b1, b2 = st.columns(2)

    with b1:
        df_bx = apply_crossfilters(df_base)
        fig_bx = px.box(
            df_bx, x='sentimen', y='review_len', color='sentimen',
            title="Panjang Teks Ulasan per Sentimen",
            labels={'review_len': 'Karakter', 'sentimen': ''},
            color_discrete_map=SENTIMENT_COLORS,
            category_orders={'sentimen': ['Positif', 'Netral', 'Negatif']},
            points=False,
        )
        fig_bx.update_traces(line=dict(width=2))
        apply_theme(fig_bx, showlegend=False)
        st.plotly_chart(fig_bx, use_container_width=True, key="ch_box")

    with b2:
        df_gr = apply_crossfilters(df_base)
        gr = (
            df_gr.groupby(['category', 'sentimen'])
            .agg(AvgRating=('rating', 'mean'), N=('review_id', 'count'))
            .reset_index()
        )
        fig_gr = px.bar(
            gr, x='category', y='AvgRating', color='sentimen', barmode='group',
            title="Avg Rating per Kategori & Sentimen",
            labels={'AvgRating': 'Avg Rating', 'category': '', 'sentimen': 'Sentimen'},
            color_discrete_map=SENTIMENT_COLORS,
            category_orders={'sentimen': ['Positif', 'Netral', 'Negatif']},
            text_auto='.2f',
        )
        fig_gr.update_traces(textfont=dict(size=9, color='#e8f5ec'), textposition='outside')
        apply_theme(fig_gr, yaxis=dict(range=[0, 6]))
        st.plotly_chart(fig_gr, use_container_width=True, key="ch_grouped")

    # ============================================================
    # SECTION 5: PER-COMMENT VIEW
    # ============================================================
    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">💬 Ulasan per Komentar</div>', unsafe_allow_html=True)

    # Filter & sort controls
    cmt_c1, cmt_c2, cmt_c3, cmt_c4 = st.columns([1.5, 1.5, 1.5, 3])
    with cmt_c1:
        cmt_sent = st.selectbox(
            "Sentimen",
            ["Semua", "Positif", "Netral", "Negatif"],
            key="cmt_sent"
        )
    with cmt_c2:
        cmt_cat = st.selectbox(
            "Kategori",
            ["Semua"] + sorted(df_base['category'].unique().tolist()),
            key="cmt_cat"
        )
    with cmt_c3:
        cmt_sort = st.selectbox(
            "Urutkan",
            ["Rating Tertinggi", "Rating Terendah", "Terpanjang", "Terpendek"],
            key="cmt_sort"
        )
    with cmt_c4:
        cmt_search = st.text_input(
            "Cari kata dalam ulasan",
            placeholder="Ketik keyword...",
            key="cmt_search",
            label_visibility="collapsed"
        )

    df_cmt = apply_crossfilters(df_base)
    if cmt_sent != "Semua":
        df_cmt = df_cmt[df_cmt['sentimen'] == cmt_sent]
    if cmt_cat != "Semua":
        df_cmt = df_cmt[df_cmt['category'] == cmt_cat]
    if cmt_search.strip():
        df_cmt = df_cmt[df_cmt['text'].fillna('').str.contains(cmt_search.strip(), case=False, na=False)]

    sort_cfg = {
        "Rating Tertinggi": ("rating",     False),
        "Rating Terendah":  ("rating",     True),
        "Terpanjang":       ("review_len", False),
        "Terpendek":        ("review_len", True),
    }
    sc, sasc = sort_cfg[cmt_sort]
    df_cmt = df_cmt.sort_values(sc, ascending=sasc).reset_index(drop=True)

    total_cmt = len(df_cmt)
    display_n = min(100, total_cmt)

    st.caption(f"Menampilkan {display_n:,} dari {total_cmt:,} ulasan — gunakan filter untuk mempersempit")

    # Pagination
    page_size = 20
    total_pages = max(1, (display_n - 1) // page_size + 1)
    if 'cmt_page' not in st.session_state:
        st.session_state.cmt_page = 1

    # Reset page jika filter berubah
    st.session_state.cmt_page = min(st.session_state.cmt_page, total_pages)

    pg_col1, pg_col2, pg_col3 = st.columns([1, 2, 1])
    with pg_col1:
        if st.button("← Prev", key="cmt_prev", disabled=st.session_state.cmt_page <= 1):
            st.session_state.cmt_page -= 1
            st.rerun()
    with pg_col2:
        st.markdown(
            f"<div style='text-align:center;color:#7a9e85;font-size:0.85rem;padding-top:8px'>"
            f"Halaman {st.session_state.cmt_page} / {total_pages}</div>",
            unsafe_allow_html=True
        )
    with pg_col3:
        if st.button("Next →", key="cmt_next", disabled=st.session_state.cmt_page >= total_pages):
            st.session_state.cmt_page += 1
            st.rerun()

    start_idx = (st.session_state.cmt_page - 1) * page_size
    end_idx = min(start_idx + page_size, display_n)
    df_page = df_cmt.iloc[start_idx:end_idx]

    # Render komentar
    SENT_COLOR = {'Positif': '#00d46a', 'Netral': '#ffd32a', 'Negatif': '#ff4757'}
    STAR_COLOR = {1: '#ff4757', 2: '#ff6b35', 3: '#ffd32a', 4: '#a3d977', 5: '#00d46a'}

    for _, row in df_page.iterrows():
        rating_val  = int(row['rating']) if pd.notna(row['rating']) else 0
        sentimen    = str(row.get('sentimen', ''))
        category    = str(row.get('category', '')).title()
        shop        = str(row.get('shop_name', '–'))
        product     = str(row.get('product_name', ''))
        text        = str(row.get('text', '')).strip()
        review_len  = int(row.get('review_len', 0))

        s_color = SENT_COLOR.get(sentimen, '#888')
        r_color = STAR_COLOR.get(rating_val, '#ffd32a')
        stars   = '★' * rating_val + '☆' * (5 - rating_val)

        # Highlight keyword di dalam teks
        display_text = text
        if cmt_search.strip():
            import re
            kw = re.escape(cmt_search.strip())
            display_text = re.sub(
                f'({kw})',
                r'<mark style="background:#00d46a33;color:#00d46a;border-radius:4px;padding:0 2px">\1</mark>',
                display_text,
                flags=re.IGNORECASE
            )

        st.markdown(f"""
        <div style="
            background: #111a15;
            border: 1px solid #1a2e20;
            border-left: 3px solid {s_color};
            border-radius: 12px;
            padding: 14px 18px;
            margin-bottom: 10px;
        ">
            <div style="display:flex; gap:10px; align-items:center; margin-bottom:8px; flex-wrap:wrap;">
                <span style="color:{r_color}; font-size:14px; letter-spacing:1px">{stars}</span>
                <span style="
                    background:{s_color}22; color:{s_color};
                    padding:2px 10px; border-radius:20px;
                    font-size:11px; font-weight:600
                ">{sentimen}</span>
                <span style="
                    background:#1a2e2088; color:#7a9e85;
                    padding:2px 10px; border-radius:20px; font-size:11px
                ">{category}</span>
                <span style="color:#3d5945; font-size:11px">🏪 {shop}</span>
                <span style="color:#3d5945; font-size:11px; margin-left:auto">{review_len} karakter</span>
            </div>
            <p style="
                color:#e8f5ec; font-size:13.5px;
                line-height:1.65; margin:0 0 8px;
                font-family:'DM Sans',sans-serif;
            ">{display_text}</p>
            <p style="color:#3d5945; font-size:11px; margin:0; font-style:italic">{product[:80]}{'…' if len(product) > 80 else ''}</p>
        </div>
        """, unsafe_allow_html=True)

    # ─── DATA TABLE – Full Dark ────────────────────────────
    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    with st.expander("📋 Data Table — klik untuk expand", expanded=False):
        df_tbl = apply_crossfilters(df_base)
        cols = ['review_id', 'text', 'rating', 'sentimen', 'category', 'product_name', 'sold', 'shop_name']

        tbl_cols = [c for c in cols if c in df_tbl.columns]
        df_show = df_tbl[tbl_cols].head(500).copy()

        header_html = "".join(f"<th style='padding:8px 12px;text-align:left;font-size:11px;letter-spacing:.5px;text-transform:uppercase;white-space:nowrap'>{c}</th>" for c in tbl_cols)
        rows_html = ""
        for i, (_, row) in enumerate(df_show.iterrows()):
            bg = "#0a0f0d" if i % 2 == 0 else "#0d1610"
            cells = ""
            for c in tbl_cols:
                val = row[c]
                color = "#e8f5ec"
                if c == 'sentimen':
                    color = {'Positif': '#00d46a', 'Netral': '#ffd32a', 'Negatif': '#ff4757'}.get(str(val), '#e8f5ec')
                elif c == 'rating':
                    color = {1: '#ff4757', 2: '#ff6b35', 3: '#ffd32a', 4: '#a3d977', 5: '#00d46a'}.get(
                        int(val) if str(val).isdigit() else 0, '#e8f5ec')
                cells += f'<td style="padding:7px 12px;color:{color};font-size:12px;max-width:300px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">{val}</td>'
            rows_html += f'<tr style="background:{bg}">{cells}</tr>'

        table_html = f"""
        <div style="overflow-x:auto; overflow-y:auto; max-height:380px; border-radius:10px; border:1px solid #1a2e20;">
        <table style="
            width:100%; border-collapse:collapse;
            font-family:'DM Sans',sans-serif; font-size:0.82rem;
            background:#000000; color:#e8f5ec;
        ">
            <thead>
                <tr style="background:#0a1f12; position:sticky; top:0; z-index:10; color:#7a9e85;">
                    {header_html}
                </tr>
            </thead>
            <tbody>
                {rows_html}
            </tbody>
        </table>
        </div>
        """
        st.markdown(table_html, unsafe_allow_html=True)
        st.caption(f"Menampilkan {min(500, len(df_tbl)):,} dari {len(df_tbl):,} baris — sesuai filter aktif")