import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="TP - UF Mobile App Dashboard", layout="wide")

# --- STYLE - SAME COLOURS ---
st.markdown("""
<style>
.main { background-color: #F2F4F7; }
.kpi { background: white; border-radius: 12px; padding: 16px; text-align: center; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
.kpi h3 { margin: 0; font-size: 14px; color: #666; }
.kpi h1 { margin: 5px 0 0 0; font-size: 28px; color: #0B2C4A; }
.kpi-blue { border-top: 5px solid #0B2C4A; }
.kpi-green { border-top: 5px solid #1DB584; }
.kpi-red { border-top: 5px solid #E94E4E; }
.kpi-orange { border-top: 5px solid #FF7A00; }
</style>
""", unsafe_allow_html=True)

st.title("TP - UF Mobile App Dashboard")
st.markdown("**Ufone | PTCL - Mobile App CSAT Dashboard**")

FILE = "TP_UF_Mobile_App_Dashboard.xlsx"

@st.cache_data
def load_data():
    df = pd.read_excel(FILE, sheet_name="Data")
    df.columns = [str(c).strip() for c in df.columns]
    return df

df = load_data()

# --- TOP FILTERS - SAME AS BEFORE ---
f1, f2, f3 = st.columns(3)
with f1:
    all_months = sorted(df['Month'].dropna().unique().tolist())
    sel_month = st.multiselect("Month", all_months, default=all_months)
with f2:
    all_brands = sorted(df['Brand'].dropna().unique().tolist())
    sel_brand = st.multiselect("Brand", all_brands, default=all_brands)
with f3:
    all_dates = sorted(df['Date Label'].dropna().unique().tolist())
    sel_date = st.multiselect("Date Label", all_dates, default=all_dates)

f = df.copy()
if len(sel_month) > 0:
    f = f[f['Month'].isin(sel_month)]
if len(sel_brand) > 0:
    f = f[f['Brand'].isin(sel_brand)]
if len(sel_date) > 0:
    f = f[f['Date Label'].isin(sel_date)]

# --- KPIs ---
total = int(f['Total'].sum()) if 'Total' in f.columns else len(f)
sat = int(f['Satisfied'].sum()) if 'Satisfied' in f.columns else 0
dsat = int(f['Dissatisfied'].sum()) if 'Dissatisfied' in f.columns else 0
csat = (sat / total * 100) if total > 0 else 0
dsat_pct = (dsat / total * 100) if total > 0 else 0

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f'<div class="kpi kpi-blue"><h3>Total Calls</h3><h1>{total:,}</h1></div>', unsafe_allow_html=True)
with k2:
    st.markdown(f'<div class="kpi kpi-green"><h3>CSAT %</h3><h1>{csat:.2f}%</h1></div>', unsafe_allow_html=True)
with k3:
    st.markdown(f'<div class="kpi kpi-red"><h3>DSAT %</h3><h1>{dsat_pct:.2f}%</h1></div>', unsafe_allow_html=True)
with k4:
    st.markdown(f'<div class="kpi kpi-orange"><h3>Satisfied Calls</h3><h1>{sat:,}</h1></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- CHARTS ---
c1, c2 = st.columns(2)
with c1:
    st.subheader("Calls by Month")
    by_month = f.groupby('Month')['Total'].sum().reset_index()
    fig = px.bar(by_month, x='Month', y='Total', color='Month', color_discrete_sequence=['#0B2C4A','#FF7A00','#1DB584'])
    st.plotly_chart(fig, use_container_width=True)
with c2:
    st.subheader("Calls by Brand")
    by_brand = f.groupby('Brand')['Total'].sum().reset_index()
    fig2 = px.bar(by_brand, x='Brand', y='Total', color='Brand', color_discrete_sequence=['#0B2C4A','#FF7A00'])
    st.plotly_chart(fig2, use_container_width=True)

c3, c4 = st.columns(2)
with c3:
    st.subheader("CSAT vs DSAT by Month")
    trend = f.groupby('Month')[['Satisfied','Dissatisfied']].sum().reset_index()
    fig3 = px.bar(trend, x='Month', y=['Satisfied','Dissatisfied'], barmode='group', color_discrete_sequence=['#1DB584','#E94E4E'])
    st.plotly_chart(fig3, use_container_width=True)
with c4:
    st.subheader("Calls by Date Label")
    by_date = f.groupby('Date Label')['Total'].sum().reset_index()
    fig4 = px.bar(by_date, x='Date Label', y='Total', color_discrete_sequence=['#0B2C4A'])
    st.plotly_chart(fig4, use_container_width=True)

st.subheader("Filtered Data")
st.dataframe(f)