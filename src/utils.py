
from pathlib import Path

import joblib
import numpy as np
import pandas as pd


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"


# Load saved model artifacts
segmentation_model = joblib.load(
    MODEL_DIR / "customer_segmentation_model.pkl"
)

rfm_scaler = joblib.load(
    MODEL_DIR / "rfm_scaler.pkl"
)

segment_mapping = joblib.load(
    MODEL_DIR / "segment_mapping.pkl"
)

product_similarity = joblib.load(
    MODEL_DIR / "product_similarity.pkl"
)

product_descriptions = joblib.load(
    MODEL_DIR / "product_descriptions.pkl"
)



def predict_customer_segment(recency, frequency, monetary):
    """
    Predict a customer segment using RFM values.
    """

    rfm_input = pd.DataFrame(
        [[recency, frequency, monetary]],
        columns=["Recency", "Frequency", "Monetary"]
    )

    # Apply the same transformation used during training
    rfm_log = np.log1p(rfm_input)

    # Scale using the fitted training scaler
    scaled_values = rfm_scaler.transform(rfm_log)

    # Preserve feature names used during model training
    rfm_scaled = pd.DataFrame(
        scaled_values,
        columns=rfm_scaler.feature_names_in_
    )

    # Predict cluster
    cluster = int(segmentation_model.predict(rfm_scaled)[0])

    # Map cluster to business segment
    segment = segment_mapping[cluster]

    return segment



def get_product_recommendations(stock_code, top_n=5):
    """
    Return the top N products similar to the selected product.
    """

    stock_code = str(stock_code)

    if stock_code not in product_similarity.index:
        return pd.DataFrame(
            columns=["StockCode", "Description", "Similarity_Score"]
        )

    # Get similarity scores
    similarity_scores = product_similarity[stock_code]

    # Exclude the selected product
    similarity_scores = similarity_scores.drop(stock_code)

    # Get the most similar products
    top_products = similarity_scores.nlargest(top_n)

    # Build recommendation table
    recommendations = pd.DataFrame({
        "StockCode": top_products.index,
        "Description": top_products.index.map(product_descriptions),
        "Similarity_Score": top_products.values
    })

    return recommendations.reset_index(drop=True)


def get_available_products():
    """
    Return available products for the recommendation interface.
    """

    products = pd.DataFrame({
        "StockCode": product_descriptions.index.astype(str),
        "Description": product_descriptions.values
    })

    return products.sort_values("Description").reset_index(drop=True)
