import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# -----------------------------
# Sample Dataset
# -----------------------------
data = {
    "BHK": [1, 2, 2, 3, 3, 4, 4, 5],
    "Square_Feet": [500, 800, 900, 1200, 1400, 1800, 2000, 2500],
    "Location": [
        "Hyderabad",
        "Hyderabad",
        "Bangalore",
        "Bangalore",
        "Chennai",
        "Chennai",
        "Hyderabad",
        "Bangalore",
    ],
    "Price": [25, 40, 45, 60, 70, 90, 100, 120]  # Price in Lakhs
}

# Create DataFrame
df = pd.DataFrame(data)

# -----------------------------
# One-Hot Encoding
# -----------------------------
df = pd.get_dummies(df, columns=["Location"])

# -----------------------------
# Features & Target
# -----------------------------
X = df.drop("Price", axis=1)
y = df["Price"]

# -----------------------------
# Train Model
# -----------------------------
model = LinearRegression()
model.fit(X, y)

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🏠 House Price Prediction")

st.write("Enter House Details")

bhk = st.number_input(
    "Number of BHK",
    min_value=1,
    max_value=10,
    value=2
)

sqft = st.number_input(
    "Square Feet",
    min_value=300,
    max_value=5000,
    value=1000
)

location = st.selectbox(
    "Location",
    ["Hyderabad", "Bangalore", "Chennai"]
)

# -----------------------------
# Prepare User Input
# -----------------------------
input_df = pd.DataFrame({
    "BHK": [bhk],
    "Square_Feet": [sqft],
    "Location": [location]
})

# Apply same encoding
input_df = pd.get_dummies(input_df, columns=["Location"])

# Match training columns
input_df = input_df.reindex(columns=X.columns, fill_value=0)

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict Price"):
    prediction = model.predict(input_df)

    st.success(
        f"Estimated House Price: ₹ {prediction[0]:.2f} Lakhs"
    )