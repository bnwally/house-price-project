# 🏠 House Price Prediction System

An end-to-end Machine Learning web application that predicts residential property prices based on housing features.

---

## 📌 Project Architecture
- **ML Pipeline:** Scikit-Learn (ColumnTransformer, Pipeline, Random Forest Regressor).
- **Backend API:** FastAPI (Pydantic schemas, modular routers, pytest unit tests).
- **Frontend UI:** Streamlit (Interactive web interface).
- **Containerization:** Docker & Docker Compose.

---

## ⚙️ Setup & Local Execution

### 1. Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
Interactive API Docs: http://localhost:8000/docs

Health Check: http://localhost:8000/health

2. Frontend (Streamlit)
Bash
cd frontend
pip install streamlit requests
streamlit run app.py
Access UI: http://localhost:8501

3. Automated Tests
Bash
cd backend
python -m pytest -W ignore
🐳 Docker Deployment
To run the full stack using Docker Compose:

Bash
docker-compose up --build
