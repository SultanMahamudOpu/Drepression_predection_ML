@echo off
echo Installing required packages for Depression Analysis Dashboard...
echo.

echo Installing Streamlit and dependencies...
pip install streamlit
echo.

echo Installing data science packages...
pip install pandas numpy matplotlib seaborn
echo.

echo Installing machine learning packages...
pip install scikit-learn scipy
echo.

echo Installing visualization packages...
pip install plotly
echo.

echo Installation completed!
echo.
echo You can now run the application using:
echo streamlit run app.py
echo.
echo Or simply double-click run_app.bat
pause