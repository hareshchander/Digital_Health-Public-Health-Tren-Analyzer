import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import re
import datetime
import google.generativeai as genai
from processor import extract_text
from utils import parse_medical_data, get_styled_df, extract_date, REFERENCE_RANGES, classify_value

# Page configuration
st.set_page_config(page_title="Digital Health - Public Health Trend Analyzer", layout="wide")

# Safety Disclaimer
DISCLAIMER = """
**Disclaimer:** This application is for educational and informational purposes only and does not provide medical advice. 
Always consult a qualified healthcare professional. This system does NOT provide diagnosis, treatment, or medical advice.
"""

st.sidebar.markdown(DISCLAIMER)
st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Gemini API Key (Optional)", type="password", help="Needed for AI-based summaries.")

# Sample Files Section
st.sidebar.title("🧪 Test Samples")
sample_files = ["sample_report_1.txt", "sample_report_2.txt", "medical_report_july.pdf", "medical_report_august.pdf"]
for f_name in sample_files:
    try:
        with open(f_name, "rb") as f:
            st.sidebar.download_button(label=f"Download {f_name}", data=f, file_name=f_name)
    except FileNotFoundError:
        pass

st.title("🏥 Digital Health - Public Health Trend Analyzer")

st.markdown("""
Analyze your medical reports and track health trends over time. 
Upload PDF, Image, or Text files to get started.
""")

# Initialize Session State
if 'all_data' not in st.session_state:
    st.session_state.all_data = []

def get_ai_summary(data_df):
    if not api_key:
        return "Please provide a Gemini API Key in the sidebar for an AI-generated summary."
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = f"""
        Analyze the following health data and provide an advanced, structured educational report.
        
        Data:
        {data_df.to_string()}
        
        Your report should include:
        1. TREND ANALYSIS: How have the values changed over time?
        2. EDUCATIONAL CONTEXT: What do out-of-range values generally represent in medical literature? (Mention potential issues if untreated, generically).
        3. SPECIALIST GUIDANCE: Which types of medical specialists generally handle these specific parameters?
        
        SAFETY MANDATE (STRICT):
        - DO NOT provide a personal diagnosis.
        - DO NOT say "You have X disease."
        - DO NOT suggest specific treatments or medications.
        - Use phrases like "In general medical context..." or "Literature suggests..."
        - Always include a bold disclaimer that this is NOT medical advice.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating summary: {str(e)}"

# File Uploader
uploaded_files = st.file_uploader("Upload Medical Reports", type=["pdf", "png", "jpg", "jpeg", "txt"], accept_multiple_files=True)

if uploaded_files:
    temp_data = []
    for uploaded_file in uploaded_files:
        with st.spinner(f"Processing {uploaded_file.name}..."):
            # Reset file pointer
            uploaded_file.seek(0)
            text = extract_text(uploaded_file)
            data = parse_medical_data(text)
            date = extract_date(text) or datetime.date.today().strftime("%Y-%m-%d")
            
            if data:
                data["Date"] = date
                data["Source"] = uploaded_file.name
                temp_data.append(data)
    
    if temp_data:
        st.session_state.all_data = temp_data
        
        results_df = get_styled_df(temp_data)
        
        if not results_df.empty:
            # Summary Metrics
            st.subheader("🏥 Health Dashboard Summary (Latest Report)")
            latest_data = temp_data[-1]
            latest_date = latest_data.get("Date", "Unknown")
            st.info(f"Summary based on report from {latest_date}")
            
            cols = st.columns(len(REFERENCE_RANGES))
            for i, (param, ref) in enumerate(REFERENCE_RANGES.items()):
                if param in latest_data:
                    val = latest_data[param]
                    status = classify_value(param, val)
                    delta_color = "normal" if status == "Normal" else "inverse"
                    with cols[i % len(cols)]:
                        st.metric(label=param, value=f"{val} {ref['unit']}", delta=status, delta_color=delta_color)

            # Display Table with Highlighting
            st.subheader("📋 Detailed Parameter Analysis")
            def color_status(val):
                if val == 'High' or val == 'Low':
                    return 'background-color: #ffcccc; color: #cc0000; font-weight: bold'
                return ''
            
            st.dataframe(results_df.style.applymap(color_status, subset=['Status']), use_container_width=True)
            
            # Trend Analysis
            if len(temp_data) > 1:
                st.subheader("📈 Health Parameter Trends")
                
                # Pivot data for charting
                chart_df = pd.DataFrame(temp_data)
                chart_df['Date'] = pd.to_datetime(chart_df['Date'])
                chart_df = chart_df.sort_values('Date')
                
                params_to_plot = [p for p in REFERENCE_RANGES.keys() if p in chart_df.columns]
                
                if params_to_plot:
                    selected_param = st.selectbox("Select Parameter to View Trend", params_to_plot)
                    fig = px.line(chart_df, x='Date', y=selected_param, markers=True, 
                                 title=f"{selected_param} Trend Over Time")
                    # Add reference lines
                    ref = REFERENCE_RANGES[selected_param]
                    fig.add_hline(y=ref['min'], line_dash="dash", line_color="green", annotation_text="Min Normal")
                    fig.add_hline(y=ref['max'], line_dash="dash", line_color="red", annotation_text="Max Normal")
                    
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("Not enough overlapping data points to show trends for specific parameters.")
            
            # AI Summary
            st.subheader("🤖 AI-Based Summary (Non-Diagnostic)")
            if st.button("Generate Summary"):
                summary = get_ai_summary(results_df)
                st.markdown(summary)
        else:
            st.warning("No health parameters could be extracted from the uploaded files.")
    else:
        st.warning("No data found in the uploaded files. Please ensure they contain clear medical parameters.")

else:
    st.info("Please upload one or more medical reports to begin.")

# Public Health Insight Module (Aggregated)
with st.expander("🌍 Public Health Insight Module (Anonymized Aggregates)"):
    if st.session_state.all_data:
        agg_df = pd.DataFrame(st.session_state.all_data)
        st.write("Current session aggregate statistics:")
        st.write(agg_df.describe())
    else:
        st.write("Upload data to see basic session-based statistics.")
