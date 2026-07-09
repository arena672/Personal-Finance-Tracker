# Personal Finance Tracker

A web-based Personal Finance Tracker built using **Python**, **Streamlit**, **MySQL**, **Pandas**, and **Plotly**. The application enables users to manage income and expense transactions, analyze spending habits, and visualize financial data through an interactive dashboard.

---

## Features

- ✅ Add Income and Expense Transactions
- ✅ View Complete Transaction History
- ✅ Update Existing Transactions
- ✅ Delete Transactions
- ✅ Dashboard Summary
  - Total Income
  - Total Expense
  - Net Balance
- ✅ Category-wise Expense Analysis
- ✅ Monthly Income & Expense Analytics
- ✅ Interactive Charts using Plotly
- ✅ Filter Transactions
- ✅ Export Transactions to CSV

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend Logic |
| Streamlit | Web Interface |
| MySQL | Database |
| Pandas | Data Analysis |
| Plotly | Interactive Charts |
| mysql-connector-python | Database Connectivity |

---

## Project Structure

```
Personal-Finance-Tracker/
│
├── app.py                 # Streamlit Application
├── crud.py                # CRUD Operations
├── db.py                  # Database Connection
├── config.py              # Database Configuration
├── analytics.py           # Data Analysis Functions
├── charts.py              # Plotly Chart Functions
├── requirements.txt
├── README.md
│
├── database/
│   └── schema.sql
│
└── .gitignore
```

---

## 🗄️ Database Schema

The project uses a single table:

### transactions

| Column | Type |
|---------|------|
| id | INT (Primary Key) |
| type | ENUM('Income','Expense') |
| category | VARCHAR(100) |
| amount | DECIMAL(10,2) |
| date | DATE |
| description | VARCHAR(255) |

---

## 📊 Dashboard

The dashboard provides:

- Total Income
- Total Expense
- Net Balance
- Expense Distribution (Pie Chart)
- Category-wise Expense (Bar Chart)
- Monthly Analytics

---

## Future Improvements

- User Authentication
- Budget Goals
- Recurring Transactions
- Expense Prediction using Machine Learning
- Multi-user Support
- Cloud Deployment

---

## 👨‍💻 Author

**Laxmi Yadav**

B.Tech Biotechnology, IIT Delhi
