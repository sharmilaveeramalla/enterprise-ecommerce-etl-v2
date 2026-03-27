🚀 Enterprise E-commerce ETL Pipeline

📌 Project Overview

This project implements a complete ETL (Extract, Transform, Load) pipeline for processing e-commerce transaction data.
It uses Apache Airflow for workflow orchestration, PostgreSQL for storage, and Streamlit for visualization.

---

🎯 Aim

To build a scalable ETL pipeline that extracts, transforms, and loads raw e-commerce data into a structured database and provides insights through an interactive dashboard.

---

🏗️ Architecture

CSV Data → Airflow ETL → PostgreSQL → Streamlit Dashboard

---

⚙️ Technologies Used

🖥️ Programming & Processing

- Python
- Pandas

🔄 ETL & Orchestration

- Apache Airflow

🗄️ Database

- PostgreSQL
- SQLAlchemy

📊 Visualization (Frontend)

- Streamlit
- Plotly

🐳 Tools & DevOps

- Docker
- Git & GitHub

---

📂 Project Structure

enterprise-ecommerce-etl/
│
├── BACKEND/
│   ├── dags/
│   │   └── ecommerce_etl_dag.py
│   ├── data/
│   ├── logs/
│   ├── monitoring/
│   │   └── alerts.py
│   ├── docker-compose.yml
│   ├── requirements.txt
│   └── run_etl.py
│
├── FRONTEND/
│   └── app.py
│
├── README.md
└── .gitignore

---

🔄 ETL Pipeline Workflow

1️⃣ Extract

- Reads raw data from CSV file

2️⃣ Transform

- Removes duplicates
- Handles missing values
- Creates new feature:

Revenue = Quantity × UnitPrice

3️⃣ Load

- Loads cleaned data into PostgreSQL
- Table name:

ecommerce_sales

---

📊 Output

🗄️ Database Output

- Cleaned data stored in PostgreSQL table:

ecommerce_sales

📈 Dashboard Output

- Revenue insights
- Country-wise sales
- Monthly trends
- Top products

---

▶️ How to Run

Step 1: Start Docker

docker-compose up

Step 2: Open Airflow

http://localhost:8081

Step 3: Trigger DAG

ecommerce_etl_dag

Step 4: Run Dashboard

streamlit run FRONTEND/app.py

---

🧑‍💻 Git Commands (Version Control)

Initialize repository

git init

Add files

git add .

Commit changes

git commit -m "Initial commit"

Connect to GitHub

git remote add origin https://github.com/YOUR_USERNAME/enterprise-ecommerce-etl.git

Push code

git branch -M main
git push -u origin main

Check status

git status

---

🔮 Future Enhancements

- API integration for real-time data
- Cloud deployment
- Authentication system
- Real-time streaming

---

🙌 Conclusion

This project demonstrates a complete ETL pipeline from raw data to insights using modern data engineering tools.

---

👩‍💻 Author
Sharmila Veeramalla
