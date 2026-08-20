import streamlit as st
import requests

st.set_page_config(page_title="House Price Predictor", page_icon="🏠", layout="centered")

st.title("🏠 House Price Prediction")
st.write("Enter the property details below to predict the house price.")

col1, col2 = st.columns(2)

with col1:
    location = st.text_input("Location", value="other")
    carpet_area_sqft = st.number_input("Carpet Area (sq. ft.)", min_value=10.0, max_value=20000.0, value=1200.0, step=10.0)
    floor_num = st.number_input("Floor Number", min_value=-1, max_value=100, value=2, step=1)
    bathroom = st.number_input("Bathrooms", min_value=0, max_value=20, value=2, step=1)

with col2:
    balcony = st.number_input("Balconies", min_value=0, max_value=10, value=1, step=1)
    furnishing = st.selectbox("Furnishing", ["Unfurnished", "Semi-Furnished", "Furnished"])
    transaction = st.selectbox("Transaction", ["Resale", "New Property"])
    ownership = st.selectbox("Ownership", ["Freehold", "Leasehold", "Co-operative Society", "Power of Attorney"])
    facing = st.selectbox("Facing", ["North", "South", "East", "West", "North-East", "North-West", "South-East", "South-West"])

if st.button("Predict Price", type="primary", use_container_width=True):
    payload = {
        "location": location,
        "carpet_area_sqft": float(carpet_area_sqft),
        "floor_num": int(floor_num),
        "bathroom": int(bathroom),
        "balcony": int(balcony),
        "furnishing": furnishing,
        "transaction": transaction,
        "ownership": ownership,
        "facing": facing
    }
    
    with st.spinner("Calculating price..."):
        try:
            # تجربة مسار /predict أو /api/v1/predict
            url = "http://127.0.0.1:8000/predict"
            response = requests.post(url, json=payload, timeout=10)
            if response.status_code == 404:
                url = "http://127.0.0.1:8000/api/v1/predict"
                response = requests.post(url, json=payload, timeout=10)

            if response.status_code == 200:
                data = response.json()
                price = data.get("predicted_price", 0.0)
                st.success(f"### Predicted Price: ₹ {price:,.2f}")
            else:
                st.error(f"Error {response.status_code}: {response.text}")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to FastAPI server. Make sure the backend is running on http://127.0.0.1:8000")
        except Exception as e:
            st.error(f"Unexpected error: {e}")
