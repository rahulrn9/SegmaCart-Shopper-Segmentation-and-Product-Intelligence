# 🛒 SegmaCart – Shopper Segmentation & Product Intelligence

SegmaCart is a powerful E-Commerce Analytics application built using Python, Streamlit, and Machine Learning. It provides intelligent customer segmentation using RFM clustering and personalized product recommendations through item-based collaborative filtering.

This project simulates a real-world retail analytics system that can help businesses improve marketing, customer retention, and inventory decisions.

---

## 🔍 Features

### 🎯 Product Recommendation
- Item-based collaborative filtering using cosine similarity
- Hybrid recommendation structure (content + collaborative)
- Similar product suggestions based on customer behavior

### 👤 Customer Segmentation
- RFM Analysis (Recency, Frequency, Monetary)
- KMeans clustering with intuitive labels: High-Value, Regular, Occasional, At-Risk
- Real-time prediction of segment using customer inputs

### 📊 Business Intelligence
- Churn prediction using logistic regression
- Customer Lifetime Value (CLV) estimation
- Trending products & frequent bundle analysis
- Dynamic price pattern insights

### 🧰 Admin & Enhancements
- Cloud sync (Google Sheets / Firebase support structure)
- Simulated login-based user profiling
- Streamlit-based tabbed dashboard
- Model retraining and diagnostic triggers

---

## 📁 Project Structure

SegmaCart/
│
├── app.py # Main Streamlit entrypoint
├── requirements.txt
├── .gitignore
│
├── data/ # Cleaned transaction and RFM data
│ ├── simulated_data.csv
│ └── rfm_clusters.csv
│
├── models/ # Saved ML models (.pkl)
│ ├── scaler.pkl
│ ├── kmeans.pkl
│ └── product_similarity.pkl
│
├── pages/ # Streamlit UI tabs
│ ├── recommendation.py
│ ├── segmentation.py
│ ├── profile.py
│ ├── analytics.py
│ └── admin.py
│
├── images/ # Visualizations (EDA, clustering, etc.)
│ ├── plot1_transaction_volume.png
│ ├── plot2_top_products.png
│ ├── plot3_daily_revenue.png
│ └── plot4_rfm_clusters.png
│
└── utils/ # Helper functions (auth, GSheets)

yaml
Copy
Edit

---

## 🚀 How to Run

### ✅ 1. Clone the repository

```bash
git clone https://github.com/rahulrn9/SegmaCart-Shopper-Segmentation-and-Product-Intelligence.git
cd SegmaCart-Shopper-Segmentation-and-Product-Intelligence
✅ 2. Create virtual environment (optional)
bash
Copy
Edit
python -m venv venv
source venv/bin/activate     # Linux/macOS
venv\\Scripts\\activate.bat  # Windows
✅ 3. Install dependencies
bash
Copy
Edit
pip install -r requirements.txt
✅ 4. Run the Streamlit app
bash
Copy
Edit
streamlit run app.py
🔗 Live Demo (Optional)
You can deploy it on:

Streamlit Cloud

Render

[Firebase Hosting + API backend]

📊 Sample Visualizations
• Customer Segments by RFM

• Top-Selling Products

⚙️ Tech Stack
Area	Tools/Tech Used
Language	Python
Data Processing	pandas, numpy
Machine Learning	scikit-learn (KMeans, Logistic Regression)
Visualization	seaborn, matplotlib
App Interface	Streamlit
Cloud Support	Google Sheets / Firebase (optional)

💡 Future Enhancements
Product metadata (e.g. category/tags) for hybrid recommendations

Live integration with Firebase/Firestore

Automated email notifications for churn

CLTV forecasting with discounting logic

