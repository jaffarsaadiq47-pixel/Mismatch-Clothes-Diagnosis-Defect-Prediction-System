import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib
import os

def generate_synthetic_data(samples=1000):
    np.random.seed(42)
    
    # Categories
    colors = ['Red', 'Blue', 'Green', 'Yellow', 'Black', 'White', 'Purple', 'Orange', 'Grey', 'Navy']
    materials = ['Cotton', 'Polyester', 'Wool', 'Silk', 'Linen', 'Denim', 'Leather']
    styles = ['Casual', 'Formal', 'Sporty', 'Business', 'Vintage', 'Streetwear']
    occasions = ['Wedding', 'Gym', 'Office', 'Party', 'Beach', 'Hiking']

    data = []
    for _ in range(samples):
        # Item 1
        c1 = np.random.choice(colors)
        m1 = np.random.choice(materials)
        s1 = np.random.choice(styles)
        
        # Item 2
        c2 = np.random.choice(colors)
        m2 = np.random.choice(materials)
        s2 = np.random.choice(styles)
        
        occ = np.random.choice(occasions)
        
        # Simple heuristic for matching
        # 1. Same style matches well
        # 2. Black/White match everything
        # 3. Same color is sometimes a match, sometimes not (we'll say it's ok for this demo)
        
        score = 0
        if s1 == s2: score += 2
        if c1 in ['Black', 'White'] or c2 in ['Black', 'White']: score += 2
        if c1 == c2: score += 1
        
        # Material compatibility
        if m1 == 'Leather' and m2 == 'Silk': score -= 1 # Not a great match
        
        is_match = 1 if score >= 2 else 0
        
        data.append([c1, m1, s1, c2, m2, s2, occ, is_match])
        
    df = pd.DataFrame(data, columns=['color1', 'material1', 'style1', 'color2', 'material2', 'style2', 'occasion', 'is_match'])
    return df

def train():
    print("Generating data...")
    df = generate_synthetic_data()
    
    # Encoding
    le_dict = {}
    categorical_cols = ['color1', 'material1', 'style1', 'color2', 'material2', 'style2', 'occasion']
    
    X = df.drop('is_match', axis=1)
    y = df['is_match']
    
    X_encoded = X.copy()
    for col in categorical_cols:
        le = LabelEncoder()
        X_encoded[col] = le.fit_transform(X[col])
        le_dict[col] = le
        
    print("Training model...")
    X_train, X_test, y_train, y_test = train_test_split(X_encoded, y, test_size=0.2, random_state=42)
    
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    accuracy = clf.score(X_test, y_test)
    print(f"Model accuracy: {accuracy:.2f}")
    
    # Save model and encoders
    os.makedirs('backend/model', exist_ok=True)
    joblib.dump(clf, 'backend/model/mismatch_model.joblib')
    joblib.dump(le_dict, 'backend/model/encoders.joblib')
    print("Model saved to backend/model/")

if __name__ == "__main__":
    train()
