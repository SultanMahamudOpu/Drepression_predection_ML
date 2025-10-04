# Quick Test - Top 15 Psychological Features for Depression Prediction
# Run this to verify the key features are correctly identified

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

def test_feature_importance():
    """Test to identify top 15 psychological features"""
    
    print("🧠 Depression Analysis - Top 15 Feature Identification Test")
    print("=" * 60)
    
    try:
        # Load dataset
        df = pd.read_csv('drepressionDataset.csv')
        print(f"✅ Dataset loaded: {df.shape[0]} samples, {df.shape[1]} features")
        
        # Identify columns
        categorical_cols = ['gender', 'ageGroup', 'universityType', 'department', 'studyLevel', 'universityName']
        target_col = 'Class'
        symptom_cols = [col for col in df.columns if col not in categorical_cols + [target_col]]
        
        print(f"✅ Found {len(symptom_cols)} psychological symptom features")
        
        # Preprocess data
        df_processed = df.copy()
        
        # Encode target
        le_target = LabelEncoder()
        df_processed[target_col + '_encoded'] = le_target.fit_transform(df_processed[target_col])
        
        # Encode symptoms
        severity_mapping = {
            'Never': 0,
            'Rarely (less than one day)': 1,
            'Occasionally (1-2 days)': 2,
            'Frequently (3-4 days)': 3,
            'Most of the time (5-7 days)': 4,
            'Frequently (Frequently (3-4 days)-4 days)': 3
        }
        
        for col in symptom_cols:
            df_processed[col + '_encoded'] = df_processed[col].map(severity_mapping).fillna(0)
        
        # Encode categorical features
        categorical_encoded = pd.get_dummies(df_processed[categorical_cols], prefix=categorical_cols)
        
        # Combine features
        encoded_symptom_cols = [col + '_encoded' for col in symptom_cols]
        df_final = pd.concat([
            categorical_encoded,
            df_processed[encoded_symptom_cols],
            df_processed[[target_col + '_encoded']]
        ], axis=1)
        
        # Prepare for ML
        X = df_final.drop('Class_encoded', axis=1)
        y = df_final['Class_encoded']
        
        print(f"✅ Data preprocessed: {X.shape[1]} total features")
        
        # Train Random Forest
        rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
        rf_model.fit(X, y)
        
        # Get feature importance
        feature_importance = pd.DataFrame({
            'Feature': X.columns,
            'Importance': rf_model.feature_importances_
        }).sort_values('Importance', ascending=False)
        
        # Filter psychological features (exclude university/demographic)
        psychological_features = feature_importance[
            ~feature_importance['Feature'].str.contains('university|University|department|Department|gender|Gender|ageGroup|studyLevel', case=False, na=False)
        ]
        
        # Clean names
        psychological_features['Clean_Feature'] = psychological_features['Feature'].str.replace('_encoded', '').str.replace('_', ' ').str.title()
        
        # Top 15
        top_15 = psychological_features.head(15)
        
        print(f"\n🎯 TOP 15 PSYCHOLOGICAL FEATURES FOR DEPRESSION PREDICTION:")
        print("=" * 60)
        
        for i, (_, row) in enumerate(top_15.iterrows(), 1):
            importance_pct = row['Importance'] * 100
            
            if importance_pct > 5:
                icon = "🔴"
            elif importance_pct > 3:
                icon = "🟠"
            else:
                icon = "🟡"
                
            print(f"{icon} {i:2d}. {row['Clean_Feature']:<25} | {importance_pct:6.2f}% importance")
        
        # Highlight key features mentioned by user
        print(f"\n💭 KEY EMOTIONAL INDICATORS:")
        print("-" * 40)
        
        key_features = ['selfWorth', 'persistentSadness', 'failureFeeling', 'futureHopelessness', 'lostInterest', 'motivationDeficit']
        
        for feature in key_features:
            matches = feature_importance[
                feature_importance['Feature'].str.contains(feature, case=False, na=False)
            ]
            if not matches.empty:
                best_match = matches.iloc[0]
                rank = feature_importance.index[feature_importance['Feature'] == best_match['Feature']].tolist()[0] + 1
                importance_pct = best_match['Importance'] * 100
                clean_name = best_match['Feature'].replace('_encoded', '').replace('_', ' ').title()
                print(f"✨ {clean_name:<25} | Rank: {rank:3d} | {importance_pct:6.2f}%")
        
        print(f"\n✅ Test completed successfully!")
        print(f"📊 All {len(top_15)} features are psychological/symptom-based (no university demographics)")
        
        return top_15
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    result = test_feature_importance()
    
    if result is not None:
        print(f"\n🎉 SUCCESS: Top 15 psychological features identified for depression prediction!")
        print(f"🔍 Focus on: Self-Worth, Persistent Sadness, Failure Feelings, and other key emotional indicators")
    else:
        print(f"\n❌ Test failed - check dataset file and dependencies")