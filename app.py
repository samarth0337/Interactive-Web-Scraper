import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

st.set_page_config(page_title="Nexus Scraper", page_icon="🌐", layout="wide", initial_sidebar_state="collapsed")

# Inject Custom HTML/CSS for a "Cool Website" Interactive Vibe (Neon / Glassmorphism)
st.markdown("""
<style>
    /* Global Background and Fonts */
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: white;
        font-family: 'Inter', sans-serif;
    }
    
    /* Title Styling with Animation */
    .hero-title {
        font-size: 3.5rem;
        font-weight: 900;
        text-align: center;
        background: -webkit-linear-gradient(#00d2ff, #3a7bd5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from {text-shadow: 0 0 10px rgba(0, 210, 255, 0.2), 0 0 20px rgba(0, 210, 255, 0.2);}
        to {text-shadow: 0 0 20px rgba(58, 123, 213, 0.6), 0 0 30px rgba(58, 123, 213, 0.6);}
    }
    
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #d1d5db;
        margin-bottom: 30px;
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 20px;
        margin-top: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        transition: transform 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #00d2ff 0%, #3a7bd5 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 10px 24px;
        font-weight: 600;
        letter-spacing: 1px;
        transition: all 0.3s ease 0s;
        box-shadow: 0px 8px 15px rgba(0, 0, 0, 0.1);
        width: 100%;
    }
    
    .stButton>button:hover {
        background: linear-gradient(90deg, #3a7bd5 0%, #00d2ff 100%);
        box-shadow: 0px 15px 20px rgba(0, 210, 255, 0.4);
        transform: translateY(-2px);
        color: white;
    }

    /* Input fields and Selectboxes */
    .stTextInput>div>div>input, .stSelectbox>div>div>div {
        background-color: rgba(0, 0, 0, 0.2) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 10px !important;
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 20px;
        background-color: rgba(0,0,0,0.2);
        padding: 10px;
        border-radius: 15px;
    }
    .stTabs [data-baseweb="tab"] {
        color: rgba(255,255,255,0.7);
        border-radius: 10px;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background: rgba(255,255,255,0.1);
        color: #00d2ff !important;
    }
</style>
""", unsafe_allow_html=True)

# Custom Header HTML
st.markdown('<div class="hero-title">Nexus Web Scraper</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Next-Generation Interactive Data Extraction Engine &nbsp;&nbsp;|&nbsp;&nbsp; 🚀 Built by Samarth Dasare </div>', unsafe_allow_html=True)

def fetch_html(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return None

# Main Interface built with interactive Tabs
tab_prebuilt, tab_custom, tab_about = st.tabs(["🧩 Playgrounds (Templates)", "⚡ Custom Extraction Engine", "ℹ️ About Nexus"])

data = []

with tab_prebuilt:
    st.markdown('<div class="glass-card"><h3>📚 Template Data Sources</h3><p>Explore pre-configured endpoints tailored for learning and extraction testing.</p></div>', unsafe_allow_html=True)
    st.write("")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        site_choice = st.selectbox("Select Target Environment:", [
            "Quotes to Scrape API (quotes.toscrape.com)", 
            "Books to Scrape DB (books.toscrape.com)"
        ])
    with col2:
        st.write("")
        st.write("")
        start_btn = st.button("Initialize Scraper Sequence 🚀", key="prebuilt_btn")
        
    if start_btn:
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        status_text.text("Establishing connection...")
        progress_bar.progress(20)
        time.sleep(0.5)
        
        target_url = "http://quotes.toscrape.com/" if "Quotes" in site_choice else "http://books.toscrape.com/"
        html = fetch_html(target_url)
        
        status_text.text("Downloading DOM structure...")
        progress_bar.progress(60)
        time.sleep(0.5)
        
        if html:
            soup = BeautifulSoup(html, 'html.parser')
            status_text.text("Parsing schema elements...")
            progress_bar.progress(80)
            time.sleep(0.5)
            
            if "Quotes" in site_choice:
                quotes = soup.find_all('div', class_='quote')
                for q in quotes:
                    text = q.find('span', class_='text').text
                    author = q.find('small', class_='author').text
                    tags = [tag.text for tag in q.find_all('a', class_='tag')]
                    data.append({"Quote": text, "Author": author, "Tags": ", ".join(tags)})
            elif "Books" in site_choice:
                books = soup.find_all('article', class_='product_pod')
                for b in books:
                    title = b.h3.a['title']
                    price = b.find('p', class_='price_color').text
                    stock = b.find('p', class_='instock availability').text.strip()
                    data.append({"Title": title, "Price": price, "Availability": stock})
                    
            progress_bar.progress(100)
            status_text.text("Extraction Complete! ✅")
            time.sleep(0.5)
            status_text.empty()
            progress_bar.empty()
        else:
            st.error("Failed to connect to the target endpoint.")

with tab_custom:
    st.markdown('<div class="glass-card"><h3>🌐 Dynamic Element Targeter</h3><p>Aim the scraper at ANY live website using raw CSS Selectors.</p></div>', unsafe_allow_html=True)
    st.write("")
    
    target_url = st.text_input("Enter Target URL (e.g., https://example.com)", placeholder="https://example.com")
    
    col_a, col_b = st.columns([3, 1])
    with col_a:
        css_selector = st.text_input("Target CSS Selector (e.g., 'p', 'h1', '.title')", placeholder="p")
    with col_b:
        st.write("")
        st.write("")
        custom_btn = st.button("Engage Extractor ⚡", key="custom_btn")
    
    if custom_btn:
        if not target_url.startswith("http"):
            st.error("Invalid Target: Protocol missing (http:// or https://)")
        elif not css_selector:
            st.error("Invalid Target: CSS Selector cannot be empty.")
        else:
            with st.spinner("Executing Custom Target Protocol..."):
                html = fetch_html(target_url)
                if html:
                    soup = BeautifulSoup(html, 'html.parser')
                    elements = soup.select(css_selector)
                    if elements:
                        for idx, el in enumerate(elements[:50]): 
                            content = el.get_text(separator=" ", strip=True)
                            if content:
                                data.append({"ID": idx + 1, "Extracted Content": content})
                        st.success(f"Successfully harvested {len(data)} nodes.")
                    else:
                        st.warning("No nodes matched the specified CSS schema on the target.")
                else:
                    st.error("Connection failed. Target might be blocking automated requests.")

with tab_about:
    st.markdown('<div class="glass-card"><h3>ℹ️ System Overview</h3><p>This project elevates traditional command-line web scraping into a Modern Web OS experience. Built interactively for Cognifyz Task 6!</p><ul><li>Fast HTML DOM Parsing via BeautifulSoup4</li><li>Resilient connection layers with timeout handling</li><li>Interactive Glassmorphism UI Engine</li></ul></div>', unsafe_allow_html=True)

# Shared Presentation Layer below tabs
if data:
    st.markdown('---')
    col_stat1, col_stat2, col_stat3 = st.columns(3)
    col_stat1.metric("Items Scraped", len(data), "+100% Efficiency")
    col_stat2.metric("Data Format", "Tabular Matrix", "Ready")
    col_stat3.metric("System Status", "Online", "Optimal")
    
    df = pd.DataFrame(data)
    
    st.markdown("### 🗃️ Extracted Databank")
    st.dataframe(df, use_container_width=True)
    
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="💾 Download Data Matrix (CSV)",
        data=csv,
        file_name='nexus_extracted_data.csv',
        mime='text/csv',
    )
