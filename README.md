# 🏥 Digital Health - Public Health Trend Analyzer

An advanced Streamlit web application that analyzes medical reports (PDFs, Images, Text) to extract health parameters, provide educational insights, and track health trends over time.

## 🚀 Key Features
- **Multi-Format Extraction**: Supports PDF (including scanned), JPG, PNG, and TXT files.
- **Automated OCR**: Uses Tesseract OCR to read text from images and scanned documents.
- **Advanced Dashboard**: Visualizes current health status with metrics and historical trends with interactive charts.
- **Specialist Routing**: Automatically suggests relevant medical specialists (e.g., Hematologist, Endocrinologist) based on the extracted parameters.
- **Educational Guidance**: Provides context on what out-of-range values typically signify in medical literature.
- **AI-Powered Analysis**: Integrates with Gemini AI to generate structured, non-diagnostic health trend summaries.

## 🛠️ Technical Stack
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Data Engine**: [Pandas](https://pandas.pydata.org/)
- **Visuals**: [Plotly](https://plotly.com/)
- **PDF Engine**: [PyMuPDF](https://pymupdf.readthedocs.io/)
- **OCR**: [PyTesseract](https://github.com/madmaze/pytesseract)
- **AI**: [Google Generative AI (Gemini)](https://ai.google.dev/)

## ⚙️ Installation & Local Setup

### 1. Prerequisites
- Python 3.9+
- **Tesseract OCR**: 
  - [Install Tesseract](https://tesseract-ocr.github.io/tessdoc/Installation.html) and ensure it is in your system PATH.

### 2. Clone and Install
```bash
git clone https://github.com/YOUR_USERNAME/public-health-trend-analyzer.git
cd public-health-trend-analyzer
pip install -r requirements.txt
```

### 3. Run Locally
```bash
streamlit run app.py
```

## ☁️ Deployment
This project is optimized for deployment on **Streamlit Cloud**.
- The `packages.txt` file handles the installation of Tesseract on the cloud server.
- The `.streamlit/config.toml` manages the theme and server settings.

## ⚠️ Safety Disclaimer
**This application is for educational and informational purposes only.** It does NOT provide medical advice, diagnosis, or treatment plans. Always consult with a qualified healthcare professional regarding any medical concerns or results.

## 📁 Project Structure
- `app.py`: Main UI and dashboard logic.
- `processor.py`: Text extraction and OCR engine.
- `utils.py`: Medical parameter logic and reference ranges.
- `requirements.txt`: Python dependencies.
- `packages.txt`: System-level dependencies for deployment.
