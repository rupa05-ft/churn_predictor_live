import streamlit as st
import pandas as pd
import pickle

# Load the saved model and columns
model = pickle.load(open('churn_model.pkl', 'rb'))
model_columns = pickle.load(open('model_columns.pkl', 'rb'))

# Set up the website interface
st.title("Telecom Customer Churn Predictor 📊")
st.write("Enter a customer's behavior below to predict if they will leave.")

# Create input fields for the top risk factors
tenure = st.slider("Months with Company (Tenure)", 0, 72, 12)
monthly_charges = st.number_input("Monthly Charges ($)", value=50.0)
total_charges = st.number_input("Total Charges ($)", value=tenure * 50.0)
contract_type = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])

if st.button("Predict Churn Risk"):
    # 1. Create an empty dataframe with the exact columns the model expects, filled with 0s
    input_data = pd.DataFrame(columns=model_columns)
    input_data.loc[0] = 0 
    
    # 2. Fill in the user's inputs
    input_data['tenure'] = tenure
    input_data['MonthlyCharges'] = monthly_charges
    input_data['TotalCharges'] = total_charges
    
    # 3. Handle the contract type (One-Hot Encoding translation)
    if contract_type == "One year":
        input_data['Contract_One year'] = 1
    elif contract_type == "Two year":
        input_data['Contract_Two year'] = 1
    # Note: If it's Month-to-month, both above stay 0, which the model understands!

    # 4. Make the prediction
    prediction = model.predict(input_data)[0]
    
    # 5. Display the result
    if prediction == 1:
        st.error("🚨 HIGH RISK: This customer is likely to churn!")
    else:
        st.success("✅ SAFE: This customer is likely to stay.")