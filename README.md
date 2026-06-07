# 📊 Sales & Revenue Analysis Dashboard

A powerful and interactive Sales & Revenue Analysis Dashboard built with **Python**, **Streamlit**, **Pandas**, and **Plotly**.

The dashboard enables businesses and analysts to monitor sales performance, track revenue trends, identify top-performing products, and gain actionable insights through interactive visualizations.

---

## 🚀 Features

### 📂 Data Import

* Upload CSV files
* Upload Excel files (.xlsx)
* Connect to MySQL databases

### 📈 KPI Metrics

* Total Sales
* Total Revenue
* Total Orders
* Average Order Value

### 📊 Interactive Visualizations

* Revenue Trend Analysis
* Top Products by Revenue
* Revenue by Region
* Monthly Revenue Analysis

### 🎛️ Interactive Filters

* Date Range Filter
* Product Filter
* Region Filter

### 📋 Data Exploration

* Interactive Data Table
* Real-time Filtering
* Dynamic Chart Updates

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* Plotly
* SQLAlchemy
* PyMySQL
* OpenPyXL

---

## 📁 Project Structure

```text
sales-revenue-dashboard/
│
├── app.py
├── requirements.txt
├── sample_data.csv
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/sales-revenue-dashboard.git
cd sales-revenue-dashboard
```

### Create Virtual Environment (Optional)

```bash
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

---

## 📄 Sample Dataset Format

```csv
OrderID,Date,Product,Category,Region,Quantity,Price
1001,2025-01-01,Laptop,Electronics,East,2,800
1002,2025-01-02,Mouse,Accessories,West,5,20
1003,2025-01-03,Keyboard,Accessories,North,3,50
```

---

## 🧮 Revenue Calculation

Revenue is automatically calculated using:

```python
Revenue = Quantity * Price
```

---

## 📊 Dashboard Preview

### KPI Cards

* Total Sales
* Total Revenue
* Total Orders
* Average Order Value

### Charts

* Revenue Trend Line Chart
* Top Products Bar Chart
* Revenue by Region Pie Chart
* Monthly Revenue Analysis

---

## 🗄️ Database Connection

The dashboard supports MySQL database connectivity.

Example connection details:

```python
mysql+pymysql://username:password@localhost/database_name
```

Expected table structure:

```sql
SELECT * FROM sales;
```

---

## 📦 Requirements

```txt
streamlit
pandas
plotly
openpyxl
sqlalchemy
pymysql
```

---

## 🌟 Future Enhancements

* Sales Forecasting
* Profit Analysis
* Customer Segmentation
* Export Reports to PDF
* Download Filtered Data
* Advanced Business KPIs
* Machine Learning Insights

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Create a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Developed as a Data Analytics & Business Intelligence project using Python and Streamlit.
