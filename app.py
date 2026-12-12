import streamlit as st
import pandas as pd
import joblib


# Page Configuration
st.set_page_config(
    page_title="Late Delivery Risk Prediction",
    page_icon="📦",
    layout="wide"
)

# Initialize Form Version
if "form_version" not in st.session_state:
    st.session_state.form_version = 0

@st.cache_resource
def load_model():
    model = joblib.load("models/late_delivery_rf_model_final.pkl")
    preprocessor = joblib.load("models/preprocessor.pkl")

    return model, preprocessor

# Load Model and Preprocessor
try:
    model, preprocessor = load_model()

except FileNotFoundError:
    st.error("Model files not found! Please check the models folder.")
    st.stop()

except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

# Dashboard Title
st.title("📦 Late Delivery Risk Prediction")
st.subheader("Global Supply Chain Operations")

st.write(
    "Predict whether an order is at risk of late delivery "
    "using machine learning."
)

#st.success("Model and Preprocessor Loaded Successfully!")

# Project Overview
st.divider()

st.header("Project Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Dataset Records", "180,519")
col2.metric("Selected Model", "Random Forest")
col3.metric("Model Accuracy", "69.72%")

st.write(
    "This application uses machine learning to identify "
    "orders that may be at risk of late delivery."
)


# Order Details Form
st.divider()

st.header("Enter Order Details")

st.write("Provide the order information to predict delivery risk.")


with st.form(f"prediction_form_{st.session_state.form_version}"):

    col1, col2 = st.columns(2)

    with col1:

        order_type = st.selectbox(
            "Order Type",
            ["DEBIT", "TRANSFER", "PAYMENT", "CASH"]
        )

        shipping_days = st.selectbox(
            "Scheduled Shipping Days",
            [0, 1, 2, 4]
        )

        customer_segment = st.selectbox(
            "Customer Segment",
            ["Consumer", "Corporate", "Home Office"]
        )

        shipping_mode = st.selectbox(
            "Shipping Mode",
            ["Standard Class", "Second Class", "First Class", "Same Day"]
        )

    with col2:

        market = st.selectbox(
            "Market",
            ["Africa", "Europe", "LATAM", "Pacific Asia", "USCA"]
        )

        quantity = st.number_input(
            "Order Quantity",
            min_value=1,
            max_value=100,
            value=1
        )

        discount = st.number_input(
            "Order Discount",
            min_value=0.0,
            value=0.0
        )

        discount_rate = st.number_input(
            "Discount Rate",
            min_value=0.0,
            max_value=1.0,
            value=0.0
        )

    st.divider()

    st.subheader("Product and Location Details")

    col3, col4 = st.columns(2)

    with col3:

        category_name = st.text_input("Category Name")

        department_name = st.text_input("Department Name")

        latitude = st.number_input(
            "Latitude",
            value=18.0,
            format="%.6f"
        )

        longitude = st.number_input(
            "Longitude",
            value=-66.0,
            format="%.6f"
        )

        order_region = st.text_input("Order Region")

    with col4:

        product_price = st.number_input(
            "Product Price",
            min_value=0.0,
            value=100.0
        )

        item_product_price = st.number_input(
            "Order Item Product Price",
            min_value=0.0,
            value=100.0
        )

        sales = st.number_input(
            "Sales",
            min_value=0.0,
            value=100.0
        )

        order_item_total = st.number_input(
            "Order Item Total",
            min_value=0.0,
            value=100.0
        )

    submit_button = st.form_submit_button("Predict Delivery Risk")


# Generate Prediction
if submit_button:

    if not category_name.strip() or not department_name.strip() or not order_region.strip():

        st.warning("Please fill in all required text fields.")

    elif latitude < -90 or latitude > 90:

        st.warning("Latitude must be between -90 and 90.")

    elif longitude < -180 or longitude > 180:

        st.warning("Longitude must be between -180 and 180.")

    elif product_price <= 0 or item_product_price <= 0:

        st.warning("Product prices must be greater than 0.")

    else:

        input_data = pd.DataFrame([{
            "Type": order_type,
            "Days for shipment (scheduled)": shipping_days,
            "Category Name": category_name,
            "Customer Segment": customer_segment,
            "Department Name": department_name,
            "Latitude": latitude,
            "Longitude": longitude,
            "Market": market,
            "Order Item Discount": discount,
            "Order Item Discount Rate": discount_rate,
            "Order Item Product Price": item_product_price,
            "Order Item Quantity": quantity,
            "Sales": sales,
            "Order Item Total": order_item_total,
            "Order Region": order_region,
            "Product Price": product_price,
            "Shipping Mode": shipping_mode
        }])

        try:
          processed_data = preprocessor.transform(input_data)

          prediction = model.predict(processed_data)[0]

          probability = model.predict_proba(processed_data)[0][1]

          st.session_state.prediction = prediction
          st.session_state.probability = probability

        except Exception as e:
          st.error(f"Prediction failed. Please check the input details. Error: {e}")

# Display Prediction Result
if "prediction" in st.session_state:

    prediction = st.session_state.prediction
    probability = st.session_state.probability

    #st.divider()
    st.header("Prediction Result")

    if prediction == 1:
        st.error("⚠️ High Risk of Late Delivery")
    else:
        st.success("✅ Low Risk of Late Delivery")

    st.metric(
        "Late Delivery Risk Probability",
        f"{probability * 100:.2f}%"
    )

    st.progress(float(probability))

    if probability >= 0.70:
        st.warning("Very high predicted risk.")

    elif probability >= 0.50:
        st.info("Moderate to high predicted risk.")

    else:
        st.info("Lower predicted risk.")

    if st.button("New Prediction"):
        st.session_state.form_version += 1
        del st.session_state.prediction
        del st.session_state.probability
        st.rerun()