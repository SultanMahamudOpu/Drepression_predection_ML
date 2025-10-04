# Depression Analysis Streamlit Dashboard

A comprehensive web application for analyzing depression data using machine learning and interactive visualizations.

## 🌟 Features

- **Top 15 Psychological Predictors**: Focus on the most important features like Self-Worth, Persistent Sadness, and Failure Feelings
- **Interactive Data Exploration**: Visualize demographic distributions, symptom correlations, and statistical insights
- **Machine Learning Models**: Compare performance of multiple ML algorithms with feature importance analysis
- **Real-time Predictions**: Interactive tool using the top 15 psychological symptoms for accurate prediction
- **Statistical Analysis**: Comprehensive insights focusing on psychological rather than demographic factors
- **Professional Visualizations**: Beautiful charts highlighting key emotional and cognitive indicators

## 📊 Dataset

The application analyzes a depression dataset containing:
- **Demographic Information**: Gender, age group, university details
- **Psychological Symptoms**: 30+ symptoms rated on severity scale (Never to Most of the time)
- **Depression Classes**: No Depression, Mild, Moderate, Severe Depression

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Alternative installation** (if requirements.txt doesn't work):
```bash
pip install streamlit pandas numpy matplotlib seaborn scikit-learn plotly scipy
```

### Step 2: Ensure Dataset is Available

Make sure `drepressionDataset.csv` is in the same directory as `app.py`.

### Step 3: Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📱 How to Use

### Navigation
The application is organized into 5 main sections accessible via the sidebar:

1. **Overview**: Dataset summary, basic statistics, and depression class distribution
2. **Data Exploration**: Demographics visualization, symptom analysis, and correlation heatmaps
3. **Statistical Analysis**: Descriptive statistics and severity analysis by depression class
4. **Machine Learning Models**: Model performance comparison, confusion matrices, and feature importance
5. **Predictions**: Interactive tool to predict depression levels based on symptom inputs

### Features by Section

#### 🔍 Overview
- Dataset shape and basic information
- Depression class distribution pie chart
- Sample data preview
- Dataset description and context

#### 📈 Data Exploration
- Gender and age group distributions
- University type and department analysis
- Individual symptom analysis by depression class
- Symptom correlation heatmap

#### 📊 Statistical Analysis
- Descriptive statistics for all symptoms
- Average symptom severity by depression class
- Statistical insights and patterns
- Severity distribution analysis

#### 🤖 Machine Learning Models
- Performance comparison of 4 ML algorithms
- Confusion matrices for each model
- Detailed classification reports
- Feature importance analysis (Random Forest)

#### 🎯 Predictions
- Interactive symptom severity sliders
- Demographic information inputs
- Real-time depression level predictions
- Confidence scores and probability distributions
- Personalized recommendations based on prediction

## 🛠️ Technical Details

### Machine Learning Models
- **Random Forest**: Ensemble method with 100 trees
- **Extra Trees**: Extremely randomized trees
- **Gradient Boosting**: Sequential ensemble method
- **Decision Tree**: Single decision tree classifier

### Data Preprocessing
- Ordinal encoding for symptom severity (0-4 scale)
- One-hot encoding for categorical variables
- Label encoding for target classes
- Handling of data inconsistencies and missing values

### Evaluation Metrics
- Accuracy score
- Precision, Recall, F1-score
- Confusion matrices
- Feature importance analysis

## 📋 Requirements

```
streamlit==1.28.0
pandas==2.0.3
numpy==1.24.3
matplotlib==3.7.2
seaborn==0.12.2
scikit-learn==1.3.0
plotly==5.15.0
scipy==1.11.1
```

## 🎨 User Interface

The application features:
- **Responsive Design**: Works on desktop and tablet devices
- **Professional Styling**: Custom CSS for enhanced visual appeal
- **Interactive Elements**: Sliders, selectboxes, and dynamic charts
- **Color-coded Results**: Visual feedback based on depression severity
- **Information Boxes**: Contextual help and explanations

## ⚠️ Important Notes

### Medical Disclaimer
This application is for **educational and research purposes only**. The predictions and analysis provided should not replace professional medical advice, diagnosis, or treatment. If you are experiencing depression symptoms, please consult with a qualified mental health professional.

### Data Privacy
- No user input data is stored or transmitted
- All processing happens locally in your browser session
- The application does not collect personal information

## 🔧 Troubleshooting

### Common Issues

1. **"Dataset file not found" error**:
   - Ensure `drepressionDataset.csv` is in the same directory as `app.py`
   - Check file name spelling (case-sensitive)

2. **Package import errors**:
   - Install all required packages: `pip install -r requirements.txt`
   - Try updating pip: `pip install --upgrade pip`

3. **Streamlit won't start**:
   - Check if another application is using port 8501
   - Try running on a different port: `streamlit run app.py --server.port 8502`

### Performance Optimization
- The application caches data and model training results for faster performance
- Large correlation matrices may take a moment to render
- Prediction interface responds in real-time

## 📚 Educational Value

This application demonstrates:
- **Data Science Workflow**: From raw data to insights
- **Machine Learning Pipeline**: Data preprocessing, model training, evaluation
- **Statistical Analysis**: Correlation analysis, descriptive statistics
- **Web Development**: Interactive dashboard creation with Streamlit
- **Data Visualization**: Professional charts and graphs
- **User Experience Design**: Intuitive interface and navigation

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs or issues
- Suggesting new features
- Improving documentation
- Enhancing visualizations

## 📄 License

This project is for educational purposes. Please ensure proper attribution when using or modifying the code.

---

**Built with ❤️ using Streamlit, Plotly, and Scikit-learn**"# Drepression_predection_ML" 
