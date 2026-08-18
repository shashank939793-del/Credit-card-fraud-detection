import streamlit as st
import pandas as pd
import joblib 

model=joblib.load(r"C:\Users\SHASHANK\Desktop\VS code files\credit card\fraud_detection_pipeline.pkl")

st.title("Fraud Detection Prediction App")
st.markdown("please enter the transactin details and use predict button")
st.divider()
transaction_type=st.selectbox("Transaction Type",["PAYMENT","TRANSFER","CASH_OUT","DEPOSIT"])
amount=st.number_input("amount",min_value=0.00, value=1000.0)
oldbalanceOrg=st.number_input("old balance (sender)",min_value=0.00, value=10000.0)
newbalanceOrig=st.number_input("new balance (sender)",min_value=0.00, value=9000.0)
oldbalanceDest=st.number_input("old balance (receiver)",min_value=0.00, value=0.0)
newbalanceDest=st.number_input("new balance (receiver)",min_value=0.00, value=0.0)

if st.button("predict") :
    input_data = pd.DataFrame([{
        "type" : transaction_type,
        "amount" : amount,
        "oldbalanceOrg" : oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    prediction = model.predict(input_data)[0]

    st.subheader(f"Prediction: '{int(prediction)}'")

    if prediction == 1:
        st.error("This transaction can be fraud.!!!")
    else:
        st.success("This transaction looks like it is nota fraud.")    



