# 🛒 Shopper Spectrum
### Customer Segmentation and Product Recommendations in E-Commerce

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20Application-red)
![Status](https://img.shields.io/badge/Status-Core%20Implementation%20Complete-green)

## 📖 Project Overview

Shopper Spectrum is an end-to-end machine learning project that analyzes customer purchasing behavior using e-commerce transaction data.

The project combines RFM-based customer segmentation with item-based collaborative filtering to identify valuable customer groups and generate relevant product recommendations.

It transforms raw transactional data into actionable business insights through exploratory data analysis, feature engineering, unsupervised machine learning, and an interactive Streamlit application.

## 📌 Project Highlights

| Metric | Result |
|---|---:|
| Original transaction records | 541,909 |
| Cleaned transaction records | 392,692 |
| Customers analyzed | 4,338 |
| Unique products analyzed | 3,665 |
| Customer segments | 4 |
| Silhouette Score (K=4) | 0.3371 |
| Product similarity matrix | 3,665 × 3,665 |
| Recommendations per product | 5 |
| Optimized similarity artifact | 32.11 MiB |
| Application framework | Streamlit |

## 🎯 Project Objectives

- Analyze customer purchasing patterns using historical transaction data.
- Perform data cleaning, preprocessing, and exploratory data analysis.
- Segment customers using Recency, Frequency, and Monetary (RFM) analysis.
- Identify High-Value, Regular, Occasional, and At-Risk customers.
- Evaluate customer clustering using the Elbow Method and Silhouette Score.
- Develop an item-based collaborative filtering recommendation system.
- Generate the top 5 similar product recommendations.
- Build an interactive application for customer segmentation and product recommendations.

## 📊 Dataset

**Dataset:** Online Retail II

**Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

The dataset used in this project contains historical transactional information from an online retail business.

### Dataset Features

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

### Dataset Statistics

| Description | Value |
|---|---:|
| Original records | 541,909 |
| Original features | 8 |
| Missing CustomerID values | 135,080 |
| Missing Description values | 1,454 |
| Duplicate records | 5,268 |
| Cleaned records | 392,692 |
| Customers after preprocessing | 4,338 |

## 🧹 Data Cleaning and Preprocessing

The preprocessing pipeline includes:

- Removing duplicate transaction records.
- Removing records with missing customer IDs.
- Handling missing product descriptions.
- Excluding cancelled transactions.
- Removing negative and zero quantities.
- Removing negative and zero unit prices.
- Converting customer identifiers into appropriate data types.
- Calculating total transaction value.
- Preparing cleaned data for analysis and machine learning.

The total transaction value is calculated as:

`TotalPrice = Quantity × UnitPrice`

### Data Cleaning Results

| Processing Stage | Remaining Records |
|---|---:|
| Original dataset | 541,909 |
| After removing duplicates | 536,641 |
| After handling missing values | 401,604 |
| After removing cancelled transactions | 392,732 |
| After filtering non-positive quantities | 392,732 |
| After filtering non-positive prices | 392,692 |

The final cleaned dataset contains no missing values or duplicate records.

## 📈 Exploratory Data Analysis

Exploratory data analysis was performed to understand customer behavior, product demand, and revenue patterns.

### Analysis Performed

- Monthly revenue trends.
- Top 10 best-selling products.
- Country-wise revenue distribution.
- Customer spending distribution.
- Customer purchasing behavior.
- Transaction frequency analysis.

### Key Insights

- Average customer spending was approximately 2,048.69 monetary units.
- Median customer spending was approximately 668.57 monetary units.
- Customer spending follows a right-skewed distribution.
- A relatively small group of high-value customers contributes disproportionately to overall spending.
- Customer purchasing behavior varies significantly across customer groups.

## 🧠 Machine Learning Methodology

The project implements two independent machine learning modules:

1. Customer Segmentation using RFM Analysis and K-Means Clustering.
2. Product Recommendations using Item-Based Collaborative Filtering.

## 👥 Module 1: Customer Segmentation

### RFM Analysis

RFM analysis is used to evaluate customer purchasing behavior.

| Feature | Description |
|---|---|
| Recency | Number of days since the customer's last purchase |
| Frequency | Number of unique transactions made by the customer |
| Monetary | Total amount spent by the customer |

### RFM Feature Engineering

Transaction records are aggregated at the customer level to generate RFM features.

The resulting dataset contains 4,338 customers and three numerical features.

### Feature Preprocessing

Before applying K-Means clustering:

- Log transformation using `log1p` is applied to reduce feature skewness.
- StandardScaler is used to standardize the RFM features.
- The transformed features are passed to the clustering algorithm.

### K-Means Clustering

K-Means clustering is used to group customers based on similar purchasing behavior.

The model configuration includes:

- Number of clusters: 4
- Initialization: k-means++
- Random state: 42
- Number of initializations: 10

### Model Evaluation

The Elbow Method and Silhouette Score are used to evaluate different cluster configurations.

| Number of Clusters | Silhouette Score |
|---:|---:|
| 2 | 0.4323 |
| 3 | 0.3349 |
| 4 | 0.3371 |
| 5 | 0.3145 |
| 6 | 0.3108 |
| 7 | 0.3079 |
| 8 | 0.3009 |
| 9 | 0.2789 |
| 10 | 0.2778 |

Although K=2 achieved the highest Silhouette Score, K=4 was selected based on the Elbow Method and the business requirement for more granular, actionable customer segments.

The selected configuration balances clustering quality with business interpretability.

### Customer Segmentation Results

| Customer Segment | Customers | Percentage |
|---|---:|---:|
| High-Value | 713 | 16.44% |
| Regular | 1,166 | 26.88% |
| Occasional | 837 | 19.29% |
| At-Risk | 1,622 | 37.39% |
| **Total** | **4,338** | **100%** |

### Customer Segment Characteristics

| Segment | Characteristics | Business Strategy |
|---|---|---|
| High-Value | Recent, frequent, high-spending customers | Loyalty programs and exclusive offers |
| Regular | Established customers with moderate purchasing activity | Cross-selling and upselling |
| Occasional | Customers with relatively infrequent purchases | Targeted promotions |
| At-Risk | Customers with low recent purchasing activity | Reactivation and retention campaigns |

### Sample Prediction

| Input Feature | Value |
|---|---:|
| Recency | 30 days |
| Frequency | 5 transactions |
| Monetary | 2,000 |

**Predicted Customer Segment: Regular**

## 🛍️ Module 2: Product Recommendation System

### Item-Based Collaborative Filtering

The recommendation system identifies products with similar customer purchasing patterns using item-based collaborative filtering.

### Recommendation Workflow

1. Construct a customer-product purchase matrix.
2. Aggregate purchased quantities for each customer and product.
3. Transform the matrix into product-level purchase vectors.
4. Calculate cosine similarity between products.
5. Rank products based on similarity scores.
6. Exclude the selected product from its own recommendations.
7. Return the top 5 similar products.

### Customer-Product Matrix

| Metric | Value |
|---|---:|
| Customers | 4,338 |
| Products | 3,665 |
| Customer-product matrix dimensions | 4,338 × 3,665 |
| Product similarity matrix dimensions | 3,665 × 3,665 |

### Cosine Similarity

Cosine similarity measures the similarity between two product purchase vectors.

Products with higher cosine similarity scores have more similar purchasing patterns across customers.

These scores represent product similarity, not recommendation accuracy or purchase probability.

### Sample Product Recommendations

**Selected Product Stock Code:** `10002`

| Stock Code | Recommended Product | Similarity Score |
|---|---|---:|
| 10125 | MINI FUNKY DESIGN TAPES | 0.853895 |
| 23224 | CHERUB HEART DECORATION GOLD | 0.713423 |
| 23222 | CHRISTMAS TREE HANGING GOLD | 0.699006 |
| 85014A | BLACK/BLUE POLKADOT UMBRELLA | 0.626153 |
| 20682 | RED RETROSPOT CHILDRENS UMBRELLA | 0.597314 |

### Model Artifact Optimization

The product similarity matrix was optimized using float32 conversion and Joblib compression.

| Metric | Result |
|---|---:|
| Original artifact size | Approximately 102.53 MiB |
| Optimized artifact size | 32.11 MiB |
| Storage reduction | Approximately 68.7% |

The optimization reduces storage requirements while preserving the tested recommendation results.

## 🔄 Project Workflow

```mermaid
flowchart TD
    A[Raw E-Commerce Dataset] --> B[Data Cleaning and Preprocessing]
    B --> C[Exploratory Data Analysis]
    C --> D[RFM Feature Engineering]
    C --> E[Customer-Product Matrix]
    D --> F[Log Transformation and Scaling]
    F --> G[K-Means Clustering]
    G --> H[Customer Segments]
    E --> I[Cosine Similarity]
    I --> J[Product Recommendations]
    H --> K[Saved Model Artifacts]
    J --> K
    K --> L[Streamlit Application]
    L --> M[Customer and Product Insights]
```

## 🚀 Streamlit Application

The interactive Streamlit application provides a user-friendly interface for accessing both machine learning modules.

### Home Page

- Project overview.
- Customer and product statistics.
- Introduction to the machine learning modules.
- Navigation between application pages.

### Customer Segmentation Page

- Enter Recency, Frequency, and Monetary values.
- Apply the trained preprocessing pipeline.
- Predict the customer segment using K-Means.
- Display the predicted segment and its description.

### Product Recommendations Page

- Select a product from the available product catalogue.
- Retrieve similar products using the precomputed similarity matrix.
- Display the top 5 recommended products.
- View product descriptions and cosine similarity scores.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Clustering | K-Means |
| Feature Engineering | RFM Analysis |
| Recommendation System | Item-Based Collaborative Filtering |
| Similarity Measurement | Cosine Similarity |
| Model Serialization | Joblib |
| Web Application | Streamlit |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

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

### File Descriptions

| File | Purpose |
|---|---|
| app.py | Main Streamlit application |
| src/utils.py | Model loading, segmentation prediction, and recommendation functions |
| Shopper_Spectrum_Analysis.ipynb | Complete data analysis and machine learning workflow |
| customer_segmentation_model.pkl | Trained K-Means clustering model |
| rfm_scaler.pkl | Trained StandardScaler |
| segment_mapping.pkl | Cluster-to-customer-segment mapping |
| product_similarity.pkl | Optimized product similarity matrix |
| product_descriptions.pkl | Product code and description mapping |
| requirements.txt | Python project dependencies |
| .gitignore | Git exclusion configuration |

**Note:** The `data/raw/` and `data/processed/` directories are part of the local development structure. Dataset files are excluded from GitHub.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11
- Git
- pip

The application was developed and tested using Python 3.11.9.

### Step 1: Clone the Repository

```bash
git clone https://github.com/seshasai7d7-source/Shopper-Spectrum.git
cd Shopper-Spectrum
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 5: Verify Dependencies

```bash
python -m pip check
```

### Step 6: Run the Application

```bash
python -m streamlit run app.py
```

Open the following address in your browser:

http://localhost:8501

The trained model artifacts are included in the repository. Downloading the original dataset is not required to run the Streamlit application.

## 📓 Reproducing the Analysis

To reproduce the data analysis and model training:

1. Obtain the Online Retail II dataset from the source repository.
2. Prepare the CSV dataset with the column names expected by the notebook.
3. Create the `data/raw/` and `data/processed/` directories.
4. Place the prepared dataset at `data/raw/online_retail_II.csv`.
5. Open `notebooks/Shopper_Spectrum_Analysis.ipynb`.
6. Select the project's Python virtual environment.
7. Execute the notebook cells sequentially.

The notebook contains the preprocessing, exploratory data analysis, RFM feature engineering, clustering, collaborative filtering, and model serialization workflows.

## 🧪 Testing and Validation

The following checks were performed during development:

| Test | Status |
|---|---|
| Data preprocessing validation | Passed |
| Missing value and duplicate checks | Passed |
| RFM feature generation | Passed |
| K-Means model training | Passed |
| Model artifact loading | Passed |
| Customer segmentation sample prediction | Passed |
| Top 5 product recommendation test | Passed |
| Optimized similarity artifact verification | Passed |
| Python syntax validation | Passed |
| Dependency compatibility check | Passed |
| Fresh-environment dependency installation | Passed |
| Fresh-environment Streamlit launch | Passed |

## 💼 Business Applications

The project demonstrates how machine learning can support e-commerce business decisions.

Potential applications include:

- Customer retention and reactivation campaigns.
- Targeted marketing strategies.
- Customer loyalty programs.
- Product cross-selling and upselling.
- Product recommendation systems.
- Customer purchasing behavior analysis.
- Data-driven promotional strategies.
- Customer value analysis.

## ⚠️ Project Limitations

- Customer segmentation depends on historical transaction data.
- K-Means requires a predefined number of clusters.
- The recommendation system cannot recommend previously unseen products without updating the similarity matrix.
- Recommendations are based on historical purchasing patterns rather than real-time customer activity.
- Recommendation quality has been demonstrated through sample outputs, but offline ranking metrics such as Precision@K and Recall@K have not been evaluated.
- The application is designed as a machine learning portfolio project rather than a production-ready e-commerce platform.

## 🔮 Future Enhancements

- Implement hybrid recommendation techniques.
- Evaluate recommendation performance using ranking metrics.
- Compare K-Means with alternative clustering algorithms.
- Introduce customer-specific personalized recommendations.
- Add interactive business analytics dashboards.
- Support automated model retraining.
- Integrate real-time transaction data.
- Develop REST API endpoints for model inference.

## 📌 Project Status

**Core Implementation Completed**

- [x] Dataset exploration
- [x] Data cleaning and preprocessing
- [x] Exploratory data analysis
- [x] RFM feature engineering
- [x] K-Means customer segmentation
- [x] Cluster evaluation
- [x] Item-based collaborative filtering
- [x] Product recommendation system
- [x] Model artifact optimization
- [x] Streamlit application development
- [x] Local functionality testing
- [x] GitHub repository integration
- [x] Fresh-environment dependency verification
- [x] Fresh-environment application launch
- [ ] Cloud deployment
- [ ] Final deployed application verification

## 🙏 Acknowledgements

- UCI Machine Learning Repository for the Online Retail II dataset.
- Scikit-learn for machine learning algorithms and preprocessing tools.
- Streamlit for the interactive application framework.
- The Python open-source community.

## 👨‍💻 Author

**Kolla Sesha Sai**

Computer Science and Engineering – Artificial Intelligence

[GitHub](https://github.com/seshasai7d7-source) | [LinkedIn](https://linkedin.com/in/sesha-sai-kolla) | [Portfolio](https://kollaseshasai.vercel.app/)
