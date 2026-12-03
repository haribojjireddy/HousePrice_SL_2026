
import pandas as pd
import streamlit as st
from sklearn.tree import DecisionTreeClassifier

# 1. Create dataset
data = {
    'Income': [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    'Credit_Score': [600, 620, 610, 700, 730, 690, 720, 640, 710, 690],
    'Existing_Loan': [0, 0, 1, 1, 1, 0, 1, 0, 1, 0],
    'Loan_Approved': ['No', 'No', 'No', 'Yes', 'Yes',
                      'Yes', 'Yes', 'No', 'Yes', 'Yes']
}

df = pd.DataFrame(data)

# 2. Split input and output
X = df[['Income', 'Credit_Score', 'Existing_Loan']]
y = df['Loan_Approved']

# 3. Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# 4. Streamlit application
st.title("Loan Approval Prediction")

name = st.text_input("Enter your name")
income = st.number_input("Enter your income (Lakhs)")
score = st.number_input("Enter your credit score")
loan = st.selectbox("Existing Loan?", ["No", "Yes"])

# 5. Predict
if st.button("Submit"):

    existing_loan = 1 if loan == "Yes" else 0

    new_data = pd.DataFrame({
        'Income': [income],
        'Credit_Score': [score],
        'Existing_Loan': [existing_loan]
    })

    prediction = model.predict(new_data)

    st.success(f"Hello {name}!")
    st.write("Loan Approval Status:", prediction[0])
