
import streamlit as st
import pandas as pd

from src.utils import (
    predict_customer_segment,
    get_product_recommendations,
    get_available_products
)


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛍️",
    layout="wide"
)


# --------------------------------------------------
# Custom Styling
# --------------------------------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #2563EB;
    }

    .subtitle {
        font-size: 1.1rem;
        color: #64748B;
    }

    .result-card {
        padding: 20px;
        border-radius: 12px;
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        margin-top: 15px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# Load Product Data
# --------------------------------------------------

@st.cache_data
def load_products():
    return get_available_products()


products = load_products()


# --------------------------------------------------
# Sidebar Navigation
# --------------------------------------------------

st.sidebar.title("🛍️ Shopper Spectrum")

st.sidebar.markdown(
    "Customer Segmentation & Product Recommendations"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Customer Segmentation",
        "Product Recommendations"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Built with Python, Scikit-learn and Streamlit")


# --------------------------------------------------
# Home Page
# --------------------------------------------------

if page == "Home":

    st.markdown(
        '<div class="main-title">Shopper Spectrum</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Customer Segmentation and Product Recommendations '
        'in E-Commerce'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.write("""
    Welcome to Shopper Spectrum!

    This application uses machine learning to understand
    customer purchasing behaviour and recommend relevant
    products based on historical purchase patterns.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Products Available", f"{len(products):,}")
    col2.metric("Customer Segments", "4")
    col3.metric("Recommendation Type", "Top 5")

    st.markdown("### Application Modules")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("👥 Customer Segmentation")
        st.write("""
        Enter customer Recency, Frequency and Monetary values
        to identify the customer's segment.
        """)

    with col2:
        st.subheader("🛒 Product Recommendations")
        st.write("""
        Select a product to discover five similar products
        using item-based collaborative filtering.
        """)


# --------------------------------------------------
# Customer Segmentation Page
# --------------------------------------------------

elif page == "Customer Segmentation":

    st.title("👥 Customer Segmentation")

    st.write(
        "Enter customer RFM values to predict the customer segment."
    )

    st.info("""
    **RFM Metrics**

    - **Recency:** Days since the customer's last purchase.
    - **Frequency:** Number of unique invoices/orders.
    - **Monetary:** Total customer spending.
    """)

    with st.form("rfm_form"):

        col1, col2, col3 = st.columns(3)

        with col1:
            recency = st.number_input(
                "Recency (Days)",
                min_value=0,
                value=30,
                step=1
            )

        with col2:
            frequency = st.number_input(
                "Frequency (Orders)",
                min_value=1,
                value=5,
                step=1
            )

        with col3:
            monetary = st.number_input(
                "Monetary (Total Spending)",
                min_value=0.01,
                value=2000.0,
                step=100.0
            )

        submitted = st.form_submit_button(
            "Predict Customer Segment",
            use_container_width=True
        )

    if submitted:

        segment = predict_customer_segment(
            recency,
            frequency,
            monetary
        )

        st.markdown("---")
        st.subheader("Prediction Result")

        segment_descriptions = {
            "High-Value": "Highly engaged customers with strong purchasing value.",
            "Regular": "Customers with consistent purchasing behaviour.",
            "Occasional": "Customers who purchase less frequently.",
            "At-Risk": "Customers who have not purchased recently."
        }

        st.success(f"Predicted Customer Segment: {segment}")

        st.markdown(
            f"""
            <div class="result-card">
                <h3>{segment}</h3>
                <p>{segment_descriptions.get(segment, "Customer segment identified.")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )


# --------------------------------------------------
# Product Recommendations Page
# --------------------------------------------------

elif page == "Product Recommendations":

    st.title("🛒 Product Recommendations")

    st.write(
        "Select a product to discover the five most similar products."
    )

    product_options = products["StockCode"].tolist()

    selected_product = st.selectbox(
        "Search or select a product",
        options=product_options,
        format_func=lambda code: (
            f"{code} - "
            f"{products.loc[products['StockCode'] == code, 'Description'].iloc[0]}"
        )
    )

    selected_description = products.loc[
        products["StockCode"] == selected_product,
        "Description"
    ].iloc[0]

    st.info(f"Selected Product: {selected_description}")

    if st.button(
        "Get Recommendations",
        use_container_width=True
    ):

        recommendations = get_product_recommendations(
            selected_product,
            top_n=5
        )

        if recommendations.empty:

            st.warning("No recommendations found for this product.")

        else:

            st.subheader("Top 5 Recommended Products")

            st.dataframe(
                recommendations,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "StockCode": "Product Code",
                    "Description": "Product Description",
                    "Similarity_Score": st.column_config.NumberColumn(
                        "Similarity Score",
                        format="%.4f"
                    )
                }
            )

            st.caption(
                "Recommendations are based on similarities "
                "in customer purchasing patterns."
            )


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown("---")

st.caption(
    "Shopper Spectrum | Machine Learning Portfolio Project"
)
