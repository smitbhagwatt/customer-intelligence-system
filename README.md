# AI-Powered Customer Intelligence & Segmentation System

## Overview
This project is an end-to-end customer analytics and segmentation system built using Python, machine learning, and business intelligence techniques. The goal of the project is to analyze large-scale retail transaction data, uncover customer behavior patterns, and segment customers into meaningful business groups using RFM analysis and KMeans clustering.

The project processes over 1 million retail transactions from the Online Retail II dataset and transforms raw transactional data into actionable customer insights.

# Key Features
* Automated data preprocessing pipeline
* Missing value and duplicate handling
* Cancelled transaction filtering
* Outlier detection and treatment using IQR
* Feature engineering using TotalPrice
* Exploratory Data Analysis (EDA)
* Revenue trend analysis
* Country-wise revenue analysis
* Product performance analysis
* RFM (Recency, Frequency, Monetary) analysis
* KMeans clustering for customer segmentation
* Elbow Method for optimal cluster selection
* Silhouette Score evaluation
* Business-oriented customer personas
* Data visualization and reporting

# Dataset Information
Dataset Used: Online Retail II Dataset
The dataset contains transactional data from a UK-based online retail store.

### Dataset Includes:
* Invoice details
* Product information
* Customer IDs
* Purchase quantities
* Transaction dates
* Product prices
* Country information

### Dataset Scale
* 1M+ transaction records
* Real-world noisy retail data
* Missing values and cancellations
* High-value customer outliers

# Project Workflow
```text
Raw Retail Dataset
        ↓
Data Cleaning & Preprocessing
        ↓
Feature Engineering
        ↓
Exploratory Data Analysis
        ↓
RFM Analysis
        ↓
Data Scaling & Transformation
        ↓
KMeans Clustering
        ↓
Customer Segmentation
        ↓
Business Insights
```
# Tech Stack

## Programming Language
* Python

## Libraries Used
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Plotly
* Scikit-learn
* Jupyter Notebook

# Data Preprocessing Pipeline
The preprocessing pipeline was designed to prepare real-world retail transaction data for analytics and machine learning.

### Preprocessing Steps
* Removed missing customer IDs
* Removed duplicate records
* Filtered cancelled transactions
* Removed invalid quantity and price entries
* Created TotalPrice feature
* Treated outliers using the IQR method
* Generated cleaned datasets and reports

### Initial Dataset Size
* 1,067,371 rows

### Data Cleaning Results
* Removed 243,007 missing customer ID records
* Removed 26,479 duplicate rows
* Removed 18,390 cancelled transactions
* Removed 63,562 outlier records

# Exploratory Data Analysis (EDA)
The project includes extensive EDA to identify customer purchasing behavior and revenue trends.

## Analysis Performed

### Revenue Analysis
* Monthly revenue trends
* Revenue fluctuations across periods
* Seasonal purchasing behavior

### Country Analysis
* Top revenue-generating countries
* Market concentration insights

### Product Analysis
* Best-selling products
* High-demand inventory identification

### Customer Behavior Analysis
* Purchase frequency distribution
* Spending distribution
* Repeat customer behavior

# RFM Analysis
RFM analysis was used to evaluate customer behavior using:
* Recency → Days since last purchase
* Frequency → Number of purchases
* Monetary → Total spending amount

The project applies log transformation and feature scaling to improve clustering performance.

# Machine Learning: KMeans Clustering
KMeans clustering was applied to segment customers into distinct behavioral groups.

## ML Techniques Used
* Feature Scaling using StandardScaler
* Elbow Method for cluster optimization
* Silhouette Score evaluation
* KMeans clustering

## Customer Segments
* Premium Customers
* At Risk Customers
* Occasional Customers
* Lost Customers

# Key Business Insights
* A small percentage of customers contribute significantly to overall revenue.
* Customer spending distribution is highly skewed.
* Premium customers generate the highest monetary value.
* Repeat purchasing behavior exists among high-value customer groups.
* Revenue generation is concentrated within a few countries.
* Distinct customer segments enable targeted marketing strategies.

# Project Structure
```text
customer-intelligence-system/
│
├── dataset/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── eda.ipynb
│
├── outputs/
│   ├── plots/
│   ├── reports/
│   └── screenshots/
│
├── src/
│   ├── preprocessing/
│   ├── analysis/
│   ├── models/
│   └── visualization/
│
├── requirements.txt
├── README.md
└── .gitignore
```
# Visualizations

## Included Visualizations
* Monthly revenue trend
* Country-wise revenue analysis
* Product sales analysis
* Customer spending distribution
* Purchase frequency distribution
* Elbow method graph
* Customer segmentation scatter plot.

# Future Improvements
Potential future upgrades include:
* Streamlit interactive dashboard
* Customer churn prediction
* Customer Lifetime Value (CLV) analysis
* AI-powered recommendation engine
* Real-time analytics dashboard deployment.

# Installation

## Clone Repository
```bash
git clone <your-repository-link>
```

## Navigate to Project Folder
```bash
cd customer-intelligence-system
```

## Install Dependencies
```bash
pip install -r requirements.txt
```

## Run Preprocessing Pipeline
```bash
python src/preprocessing/data_cleaning.py
```

# Author
Smit Bhagwat
Student | Data Analytics & AIML Enthusiast
Focused on building AI-powered analytics systems, machine learning projects, and data-driven busines.
