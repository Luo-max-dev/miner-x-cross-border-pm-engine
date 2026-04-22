import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Miner-X Trello Dashboard", layout="wide")

# --- Custom CSS for Authentic Trello/Kanban Feel ---
st.markdown("""
    <style>
    .main { background-color: #0079BF; }
    .stColumn { background-color: #EBECF0; border-radius: 10px; padding: 15px !important; margin: 0 10px; min-height: 80vh; }
    .column-header { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-weight: 700; font-size: 1.1rem; color: #172B4D; margin-bottom: 15px; display: flex; justify-content: space-between; }
    .trello-card { background-color: white; border-radius: 8px; padding: 15px; margin-bottom: 15px; box-shadow: 0 1px 3px rgba(0,0,0,0.12); border-bottom: 2px solid #ddd; }
    .card-label { display: inline-block; height: 8px; width: 40px; border-radius: 4px; margin-bottom: 8px; }
    .label-green { background-color: #61BD4F; }
    .label-yellow { background-color: #F2D600; }
    .label-orange { background-color: #FF9F1A; }
    .label-red { background-color: #EB5A46; }
    .label-blue { background-color: #0079BF; }
    .card-title { font-weight: 600; color: #172B4D; font-size: 1rem; margin-bottom: 8px; }
    .card-footer { display: flex; justify-content: space-between; align-items: center; margin-top: 10px; font-size: 0.8rem; color: #5E6C84; }
    .avatar { width: 24px; height: 24px; border-radius: 50%; background-color: #DFE1E6; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 0.7rem; }
    .block-container { padding-top: 2rem !important; }
    </style>
""", unsafe_allow_html=True)

st.title("📋 Miner-X: Supply Chain Prospecting Board")

# --- Load and Fix Data ---
DB_FILE = "MinerX_Real_Test_Output.xlsx"

@st.cache_data(ttl=10) # 每10秒刷新一次数据
def load_and_fix_data():
    if os.path.exists(DB_FILE):
        try:
            df = pd.read_excel(DB_FILE)
            # 补齐 Status 逻辑
            if 'Status' not in df.columns:
                def infer_status(row):
                    score = row.get('Confidence Score', 0)
                    if score >= 85: return 'Done'
                    if score >= 60: return 'Review'
                    return 'In Progress'
                df['Status'] = df.apply(infer_status, axis=1)
            
            # 字段名称归一化
            mapping = {
                'company': 'Company', 
                'Confidence Score': 'Score', 
                'Decision Maker': 'Founder',
                'Official Name': 'Company' # 优先显示官方名称
            }
            for old, new in mapping.items():
                if old in df.columns and new not in df.columns:
                    df = df.rename(columns={old: new})
            return df
        except Exception:
            return pd.DataFrame()
    return pd.DataFrame()

df = load_and_fix_data()

# --- Kanban Columns ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="column-header">💡 新发现 (Ideas) <span>...</span></div>', unsafe_allow_html=True)
    st.markdown("""
        <div class="trello-card">
            <div class="card-label label-green"></div>
            <div class="card-title">Sustainable Roasters NSW Batch</div>
            <div class="card-footer"><span>🕒 Today</span><div class="avatar">PM</div></div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown('<div class="column-header">🚧 校验中 (In Progress) <span>...</span></div>', unsafe_allow_html=True)
    if not df.empty and 'Status' in df.columns:
        in_progress = df[df['Status'] == 'In Progress']
        for _, lead in in_progress.iterrows():
            st.markdown(f'<div class="trello-card"><div class="card-label label-yellow"></div><div class="card-title">{lead.get("Company", "Unknown")}</div><div class="card-footer"><span>🔄 Verifying...</span><div class="avatar">AI</div></div></div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="column-header">🔍 待复核 (Review) <span>...</span></div>', unsafe_allow_html=True)
    if not df.empty and 'Status' in df.columns:
        review_leads = df[df['Status'] == 'Review']
        for _, lead in review_leads.iterrows():
            st.markdown(f'<div class="trello-card"><div class="card-label label-orange"></div><div class="card-title">{lead.get("Company", "Unknown")}</div><div class="card-footer"><span>⚠️ Score: {lead.get("Score", 0)}%</span><div class="avatar">SA</div></div></div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="column-header">✅ 已完成 (Done) <span>...</span></div>', unsafe_allow_html=True)
    if not df.empty and 'Status' in df.columns:
        done_leads = df[df['Status'] == 'Done']
        for _, lead in done_leads.iterrows():
            st.markdown(f'<div class="trello-card"><div class="card-label label-blue"></div><div class="card-title">{lead.get("Company", "Unknown")}</div><div class="card-meta">👤 {lead.get("Founder", "N/A")}</div><div class="card-footer"><span style="color: green; font-weight: bold;">Score: {lead.get("Score", 0)}%</span><div class="avatar">OK</div></div></div>', unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.header("⚙️ Board Settings")
    st.write(f"Last Refresh: {pd.Timestamp.now().strftime('%H:%M:%S')}")
    if st.button("Force Refresh Data"):
        st.cache_data.clear()
        st.rerun()
