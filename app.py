import numpy as np
import pandas as pd
import streamlit as st
import pickle
import sklearn

with open("Electrictybill.pkl", "rb") as f:
    model = pickle.load(f)

st.title("Electrictybill")
st.caption("Machine learning Based Electrictybill")

st.subheader("enter details")

Fan = int(st.number_input("Fan", value=0))

Refrigerator = st.number_input("Refrigerator", value=0.0, format="%.1f")

AirConditioner = st.number_input("AirConditioner", value=0.0, format="%.1f")

Television = st.number_input("Television", value=0.0, format="%.1f")

Monitor = st.number_input("Monitor", value=0.0, format="%.1f")

MotorPump = int(st.number_input("MotorPump", value=0))

Month = int(st.number_input("Month", value=0))


city = st.selectbox("City", ['Gurgaon', 'Noida', 'Pune', 'Shimla', 'Ratnagiri', 'Ahmedabad',
       'Vadodara', 'Navi Mumbai', 'Hyderabad', 'Chennai', 'Nagpur',
       'Mumbai', 'New Delhi', 'Kolkata', 'Faridabad', 'Dahej'])


company = st.selectbox("Company", ['NHPC', 'NTPC Pvt. Ltd.',
       'Ratnagiri Gas and Power Pvt. Ltd. (RGPPL)',
       'GE T&D India Limited', 'Guj Ind Power', 'Jaiprakash Power',
       'Reliance Power', 'Jyoti Structure',
       'Unitech Power Transmission Ltd.', 'TransRail Lighting',
       'Orient Green',
       'Optibelt Power Transmission India Private Limited',
       'Tata Power Company Ltd.', 'JSW Energy Ltd.', 'CESC',
       'Bonfiglioli Transmission Pvt. Ltd.', 'Kalpataru Power',
       'Ringfeder Power Transmission India Pvt. Ltd.',
       'KEC International', 'Sunil Hitech Eng', 'NLC India',
       'Torrent Power Ltd.',
       'Toshiba Transmission & Distribution Systems (India) Pvt. Ltd.',
       'SJVN Ltd.', 'Reliance Energy', 'Adani Power Ltd.',
       'Sterlite Power Transmission Ltd',
       'L&T Transmission & Distribution', 'Indowind Energy',
       'Neueon Towers / Sujana Towers Ltd.', 'Power Grid Corp',
       'Maha Transco – Maharashtra State Electricity Transmission Co, Ltd.'])

MonthlyHours = int(st.number_input("MonthlyHours", value=0))

TariffRate = st.number_input("TariffRate", value=0.0, format="%.1f")

if st.button("🚀ElectricityBill"):
    input_df = pd.DataFrame([{'Fan' : Fan, 
                              'Refrigerator' : Refrigerator, 
                              'AirConditioner' : AirConditioner, 
                              'Television' : Television, 
                              'Monitor' : Monitor,
                              'MotorPump' : MotorPump, 
                              'Month' : Month, 
                              'City' : city, 
                              'Company' : company,
                              'MonthlyHours' : MonthlyHours, 
                              'TariffRate' : TariffRate, }])
    
    result = model.predict(input_df)[0]
    st.metric(
        label="🚀ElectricityBill",
        value=f"{result:,.2f}"
    )
