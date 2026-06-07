# 📊 AI Sales Dashboard

## 📌 Project Overview

The AI Sales Dashboard is an interactive web application built using Streamlit. It helps users analyze advertising data and understand how different marketing channels (TV, Radio, Newspaper) impact sales.

This dashboard provides a clear and visual representation of the dataset through charts, key metrics, and filters, making data analysis easy and interactive.
## 🎯 Objectives
* Analyze advertising dataset
* Understand relationship between ad spending and sales
* Provide insights using visualizations
* Enable interactive data exploration
## 📂 Dataset Information
The dataset used in this project is the **Advertising Dataset**, which contains the following columns:
* **TV** – Advertising budget spent on TV
* **Radio** – Advertising budget spent on Radio
* **Newspaper** – Advertising budget spent on Newspaper
* **Sales** – Sales generated
## 🧹 Data Cleaning
* Removed missing values using `dropna()`
* Ensured all columns are in proper format
* Checked dataset consistency
## 📌 Key Features (KPIs)
* 💰 Total Sales
* 📈 Average Sales
* 📊 Channel-wise analysis
## 📊 Visualizations Included
1. Scatter Plot – Sales vs Advertising Channel
2. Bar Chart – Average Advertising Spend
3. Pie Chart – Contribution of Each Channel
4. Line Chart – Sales Trend
5. Heatmap – Correlation Between Variables
## 🔍 Interactive Features
* Dropdown filter to select advertising channel
* Dynamic charts based on user selection
## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Plotly
* Streamlit
## ▶️ How to Run the Project

### Step 1: Install required libraries

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit
```

### Step 2: Navigate to project folder

```bash
cd AI_Dashboard_Project
```

### Step 3: Run the application

```bash
streamlit run ai_dashboard.py
```

### Step 4:

Open the browser link shown in terminal (usually http://localhost:8501)
## 📈 Insights and Findings
* TV advertising has the strongest impact on sales
* Radio shows moderate influence
* Newspaper has the least effect on sales
* Increasing TV budget can significantly improve sales
## ✅ Conclusion
The dashboard clearly shows that TV advertising is the most effective marketing channel. Businesses should focus more on TV ads to maximize their sales performance.
## 🚀 Future Improvements
* Add more datasets
* Include advanced analytics (ML models)
* Improve UI design
* Add real-time data updates