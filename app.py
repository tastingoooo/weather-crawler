import streamlit as st
import sqlite3
import pandas as pd
import streamlit.components.v1 as components
import os
from crawler import fetch_cwa_agri_weather

# 設定頁面配置
st.set_page_config(
    page_title="溫度分布 - 中央氣象署",
    page_icon="🌡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 設定資料庫路徑（記憶體資料庫用於 Streamlit Cloud）
DB_PATH = ":memory:" if os.environ.get("STREAMLIT_RUNTIME_ENV") else "data.db"

# 在應用啟動時自動抓取最新資料
@st.cache_resource
def get_database_connection():
    """建立並初始化資料庫連接"""
    try:
        # 執行爬蟲獲取資料
        fetch_cwa_agri_weather(DB_PATH)
        return DB_PATH
    except Exception as e:
        st.error(f"資料抓取失敗: {e}")
        return None

# 執行資料抓取
with st.spinner('正在獲取最新氣象資料...'):
    db_path = get_database_connection()

# 自訂 CSS 樣式
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #0066CC 0%, #004080 100%);
        color: white;
        padding: 1.5rem 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 2rem;
        font-weight: 600;
    }
    
    .main-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1rem;
        opacity: 0.9;
    }
    
    .info-box {
        background: #F8F9FA;
        border-left: 4px solid #0066CC;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# 頁面標題
st.markdown("""
<div class="main-header">
    <h1>🌡️ 溫度分布</h1>
    <p>中央氣象署 - 一週農業氣象預報</p>
</div>
""", unsafe_allow_html=True)

# 顯示模式選擇
view_mode = st.radio(
    "選擇顯示模式",
    ["🗺️ 互動式地圖 (HTML)", "📊 資料視覺化 (Streamlit)"],
    horizontal=True
)

st.markdown("---")

# 資料庫連接
@st.cache_data(ttl=300)
def load_data(database_path):
    """從 SQLite 資料庫載入溫度資料"""
    try:
        conn = sqlite3.connect(database_path)
        query = "SELECT location, date, max_temperature, min_temperature FROM temperature ORDER BY location, date"
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"資料庫讀取錯誤: {e}")
        return pd.DataFrame()

# 載入資料
df = load_data(db_path) if db_path else pd.DataFrame()

# 檢查是否有資料
if df.empty:
    st.markdown("""
    <div class="info-box">
        <strong>⚠️ 尚無資料</strong><br>
        請先執行爬蟲程式以獲取最新資料：<code>python crawler.py</code>
    </div>
    """, unsafe_allow_html=True)
else:
    if view_mode == "🗺️ 互動式地圖 (HTML)":
        # 嵌入 HTML 地圖
        st.markdown("### 🗺️ 台灣溫度分布互動地圖")
        st.markdown("點擊地圖上的標記查看該地區的溫度趨勢")
        
        # 讀取 HTML 檔案內容
        try:
            with open("index.html", "r", encoding="utf-8") as f:
                html_content = f.read()
            
            # 直接嵌入 HTML 內容
            components.html(html_content, height=1400, scrolling=True)
            
        except FileNotFoundError:
            st.error("找不到 index.html 檔案，請確認檔案存在於專案目錄中。")
        
    else:
        # Streamlit 版本的視覺化
        st.markdown("### 📊 Streamlit 資料視覺化")
        st.info("此模式顯示原始的 Streamlit 圖表和地圖")
        
        # 簡單的資料表格顯示
        st.markdown("#### 📋 溫度資料總覽")
        
        # 選擇地區
        regions = ["所有地區"] + sorted(df["location"].unique().tolist())
        selected_region = st.selectbox("選擇地區", regions)
        
        if selected_region == "所有地區":
            display_df = df.copy()
        else:
            display_df = df[df["location"] == selected_region].copy()
        
        # 格式化顯示
        display_df.columns = ["地區", "日期", "最高溫 (°C)", "最低溫 (°C)"]
        
        st.dataframe(
            display_df,
            width='stretch',
            hide_index=True
        )
        
        # 統計資訊
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("資料筆數", len(display_df))
        with col2:
            st.metric("最高溫", f"{display_df['最高溫 (°C)'].max()}°C")
        with col3:
            st.metric("最低溫", f"{display_df['最低溫 (°C)'].min()}°C")
        with col4:
            avg_temp = (display_df['最高溫 (°C)'].mean() + display_df['最低溫 (°C)'].mean()) / 2
            st.metric("平均溫度", f"{avg_temp:.1f}°C")

# 頁尾資訊
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9rem; padding: 2rem 0;'>
    <strong>中華民國交通部中央氣象署</strong><br>
    資料來源：中央氣象署開放資料平台<br>
    地址：100006 臺北市中正區公園路64號 | 總機：(02)2349-1000
</div>
""", unsafe_allow_html=True)
