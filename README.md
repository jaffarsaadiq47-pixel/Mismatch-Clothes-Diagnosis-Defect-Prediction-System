# Mismatch Clothes Diagnosis System

An AI-powered dashboard that diagnoses outfit combinations to identify style mismatches.

## Deployment
Configuration for Vercel is available in [vercel.json](file:///c:/Users/jaffa/Mismatch%20Clothes%20Diagnosis%20System/vercel.json).
To deploy:
1. Push your code to GitHub.
2. Link your repository to a new project on Vercel.
3. Vercel will automatically detect the configuration and deploy the frontend and API.

## 🚀 Features
- **AI-Powered Diagnosis**: Uses a Scikit-learn Random Forest model to analyze color harmony, material compatibility, and style consistency.
- **Unified Dashboard**: Premium React (Vite) interface served directly via FastAPI.
- **Modern UI**: Glassmorphism design with responsive elements.
- **PostgreSQL Ready**: Models defined for scalable data storage.

## 🛠️ Tech Stack
- **Frontend**: React, Vite, Custom CSS
- **Backend**: FastAPI, SQLAlchemy
- **ML**: Scikit-Learn, Pandas, Joblib
- **Deployment**: Vercel (Serverless Functions)

## ⚡ Quick Start

### 1. Install Dependencies
```bash
# Backend
pip install -r backend/requirements.txt

# Frontend
cd frontend
npm install
```

### 2. Train the Model
```bash
python ml/train_model.py
```

### 3. Run the System
```bash
# From project root
python -m uvicorn backend.main:app --reload
```
Open [http://localhost:8000](http://localhost:8000)

## 📁 Project Structure
- `backend/`: FastAPI application and database models.
- `frontend/`: React source code and design system.
- `ml/`: Model training scripts and synthetic data generation.
- `render.yaml`: Deployment blueprint.
