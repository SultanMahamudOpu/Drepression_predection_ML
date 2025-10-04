# Installation Instructions for Depression Analysis Dashboard

## Quick Start Guide

### Method 1: Automatic Installation (Recommended)

1. **Double-click** `install_packages.bat` to automatically install all required packages
2. **Double-click** `run_app.bat` to start the application

### Method 2: Manual Installation

Open Command Prompt or PowerShell and run these commands:

```bash
# Install core packages
pip install streamlit pandas numpy

# Install visualization packages  
pip install matplotlib seaborn plotly

# Install machine learning packages
pip install scikit-learn scipy
```

### Method 3: Using requirements.txt

```bash
pip install -r requirements.txt
```

## Running the Application

After installation, run:

```bash
streamlit run app.py
```

The application will open in your web browser at http://localhost:8501

## File Structure

Your folder should contain:
- `app.py` - Main Streamlit application
- `drepressionDataset.csv` - Dataset file  
- `requirements.txt` - Package dependencies
- `README.md` - Detailed documentation
- `install_packages.bat` - Automatic installer
- `run_app.bat` - Application launcher

## Troubleshooting

### If packages won't install:
1. Update pip: `pip install --upgrade pip`
2. Try Python module method: `python -m pip install streamlit`
3. Check Python version: `python --version` (should be 3.8+)

### If dataset not found:
- Ensure `drepressionDataset.csv` is in the same folder as `app.py`
- Check file name spelling (case-sensitive)

### If port is busy:
- Try different port: `streamlit run app.py --server.port 8502`

## Features Overview

✅ **Interactive Dashboard** - Beautiful web interface
✅ **Data Exploration** - Visualize demographics and symptoms  
✅ **Statistical Analysis** - Comprehensive data insights
✅ **Machine Learning** - 4 different ML models comparison
✅ **Real-time Predictions** - Interactive depression assessment
✅ **Professional Visualizations** - Charts, graphs, and heatmaps

## Need Help?

If you encounter any issues:
1. Check that all files are in the correct folder
2. Verify Python and pip are properly installed
3. Try running commands in administrator mode
4. Ensure stable internet connection for package downloads

---
**Ready to explore depression analysis with machine learning!** 🧠📊