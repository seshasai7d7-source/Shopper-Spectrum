# 🛒 Shopper Spectrum
### Customer Segmentation and Product Recommendations in E-Commerce

Shopper Spectrum is a machine learning project focused on understanding customer purchasing behavior through transaction data. It combines RFM-based customer segmentation and collaborative filtering to identify valuable customer groups and generate personalized product recommendations.

The project aims to transform raw e-commerce transaction data into actionable business insights using machine learning and data analytics.

## 🎯 Project Objectives

- Analyze customer purchasing patterns using transaction data.
- Segment customers based on Recency, Frequency, and Monetary (RFM) analysis.
- Identify high-value, regular, occasional, and at-risk customers.
- Develop an item-based collaborative filtering recommendation system.
- Recommend the top 5 similar products based on purchase history.
- Build an interactive Streamlit application for real-time predictions.

## 📊 Dataset

**Dataset:** Online Retail II

**Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

The dataset contains transactional information from an online retail business.

| Column | Description |
|---|---|
| InvoiceNo | Transaction identification number |
| StockCode | Unique product code |
| Description | Product name |
| Quantity | Number of products purchased |
| InvoiceDate | Transaction date and time |
| UnitPrice | Price per product |
| CustomerID | Unique customer identifier |
| Country | Customer's country |

## 🧠 Machine Learning Approaches

### 1. Customer Segmentation

**Approach:** RFM Analysis + K-Means Clustering

Customer purchasing behavior will be evaluated using:

- Recency: Number of days since the customer's last purchase.
- Frequency: Number of transactions made by the customer.
- Monetary: Total amount spent by the customer.

Expected customer segments:

- High-Value Customers
- Regular Customers
- Occasional Customers
- At-Risk Customers

### 2. Product Recommendation System

**Approach:** Item-Based Collaborative Filtering

- Construct a Customer-Product purchase matrix.
- Calculate product similarities using Cosine Similarity.
- Identify products with similar purchasing patterns.
- Recommend the top 5 similar products for a selected product.

## 🛠️ Technology Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Recommendation System:** Collaborative Filtering, Cosine Similarity
- **Clustering:** K-Means
- **Web Application:** Streamlit
- **Development:** Jupyter Notebook, VS Code
- **Version Control:** Git and GitHub

## 📁 Project Structure

```text
Shopper-Spectrum/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── Shopper_Spectrum_Analysis.ipynb
│
├── models/
│
├── src/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 📱 Planned Streamlit Application

The application will contain two primary modules:

**1. Product Recommendations**
- Enter a product name.
- Generate recommendations.
- Display the top 5 similar products.

**2. Customer Segmentation**
- Enter Recency, Frequency, and Monetary values.
- Predict the customer's cluster.
- Display the corresponding customer segment.

## 📈 Expected Business Applications

- Targeted marketing campaigns.
- Personalized product recommendations.
- Customer retention strategies.
- Customer lifetime value analysis.
- Inventory and demand optimization.

## 🚧 Project Status

**Currently in Development**

The project will be implemented incrementally, covering dataset exploration, preprocessing, exploratory data analysis, customer segmentation, product recommendations, model evaluation, and Streamlit deployment.

## 👨‍💻 Author

**Kolla Sesha Sai**

Computer Science and Engineering – Artificial Intelligence

[GitHub](https://github.com/seshasai7d7-source) | [LinkedIn](https://linkedin.com/in/sesha-sai-kolla)