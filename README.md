# 🛒 Shopper Spectrum
### Customer Segmentation and Product Recommendations in E-Commerce

Shopper Spectrum is a machine learning project that analyzes customer purchasing behavior using e-commerce transaction data. It combines RFM-based customer segmentation with item-based collaborative filtering to identify valuable customer groups and generate product recommendations.

The project transforms transactional data into actionable business insights through data analysis, machine learning, and an interactive Streamlit application.

## 🎯 Project Objectives

- Analyze customer purchasing patterns using transaction data.
- Segment customers using Recency, Frequency, and Monetary (RFM) analysis.
- Identify High-Value, Regular, Occasional, and At-Risk customers.
- Develop an item-based collaborative filtering recommendation system.
- Generate the top 5 similar product recommendations.
- Build an interactive application for customer segmentation and product recommendations.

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

## 🧹 Data Preprocessing and EDA

The preprocessing workflow includes:

- Removing duplicate records.
- Handling missing customer IDs and product descriptions.
- Excluding cancelled transactions.
- Removing non-positive quantities and prices.
- Calculating total transaction value.
- Exploring monthly revenue, popular products, country-wise revenue, and customer spending patterns.

## 🧠 Machine Learning Approaches

### 1. Customer Segmentation

**Approach:** RFM Analysis + K-Means Clustering

Customer purchasing behavior is evaluated using:

- **Recency:** Number of days since the customer's last purchase.
- **Frequency:** Number of unique transactions made by the customer.
- **Monetary:** Total amount spent by the customer.

Log transformation and StandardScaler are applied before K-Means clustering.

Four actionable customer segments are identified:

- High-Value Customers
- Regular Customers
- Occasional Customers
- At-Risk Customers

The number of clusters is evaluated using the Elbow Method and Silhouette Score. Four clusters are selected to provide actionable business segments.

### 2. Product Recommendation System

**Approach:** Item-Based Collaborative Filtering

- Construct a customer-product purchase matrix.
- Calculate product similarities using cosine similarity.
- Identify products with similar customer purchasing patterns.
- Generate the top 5 recommendations for a selected product.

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
├── models/
│   ├── customer_segmentation_model.pkl
│   ├── product_descriptions.pkl
│   ├── product_similarity.pkl
│   ├── rfm_scaler.pkl
│   └── segment_mapping.pkl
│
├── notebooks/
│   └── Shopper_Spectrum_Analysis.ipynb
│
├── src/
│   ├── __init__.py
│   └── utils.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Streamlit Application

The interactive application contains three pages:

### Home
- Project overview.
- Product and customer segment statistics.
- Navigation to the two main modules.

### Customer Segmentation
- Enter Recency, Frequency, and Monetary values.
- Predict the customer's segment using the trained K-Means model.
- Display the corresponding business segment and description.

### Product Recommendations
- Select a product from the available product catalogue.
- Generate the top 5 similar product recommendations.
- Display product descriptions and similarity scores.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/seshasai7d7-source/Shopper-Spectrum.git
cd Shopper-Spectrum
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`.

**Note:** The trained model artifacts in the `models/` directory are required to run the application. The raw and processed datasets are excluded from GitHub.

## 📈 Business Applications

- Targeted marketing campaigns.
- Personalized product recommendations.
- Customer retention strategies.
- Customer lifetime value analysis.
- Inventory and demand optimization.

## 📌 Project Status

**Core implementation and local application testing completed.**

The project includes data preprocessing, exploratory data analysis, RFM feature engineering, K-Means customer segmentation, item-based collaborative filtering, saved model artifacts, and a functional Streamlit application.

## 👨‍💻 Author

**Kolla Sesha Sai**  
Computer Science and Engineering – Artificial Intelligence

[GitHub](https://github.com/seshasai7d7-source) | [LinkedIn](https://linkedin.com/in/sesha-sai-kolla)
