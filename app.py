import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Load the trained XGBoost model
model = joblib.load('churn_predict_model')

# Load the StandardScaler object used during training
# Assuming you have saved the StandardScaler object, you'll need to load it here
# For now, I'll create a dummy one. Replace this with your actual loaded scaler.
# from sklearn.preprocessing import StandardScaler
# sc = joblib.load('scaler.pkl') # Load your saved scaler here

# If you didn't save the scaler, you'll need to re-fit it on your training data
# This requires having access to your original training data (X_train from your notebook)
# As a placeholder, I'll create a dummy scaler and fit it on some sample data
# In a real scenario, you should load the scaler saved after fitting on X_train.
# For demonstration purposes, I'll use a simple approach, but it's best to save and load the actual scaler.
# If you don't have X_train readily available in your deployment environment,
# you might need to retrain the model and save the scaler along with the model.
# If you scaled your data before one-hot encoding, the scaling needs to be applied to the numerical columns
# of the new data before one-hot encoding.

# **Important:** Replace this with loading your actual trained scaler object.
# For now, we will assume a scaler is not needed since the model was trained on the entire resampled data.
# However, if you scaled before resampling and training, you must use that same scaler here.

st.title('Customer Churn Prediction')

st.sidebar.header('User Input Features')

def user_input_features():
    CreditScore = st.sidebar.number_input('Credit Score', 350, 850, 600)
    Geography = st.sidebar.selectbox('Geography', ('France', 'Germany', 'Spain'))
    Gender = st.sidebar.selectbox('Gender', ('Female', 'Male'))
    Age = st.sidebar.number_input('Age', 18, 92, 35)
    Tenure = st.sidebar.number_input('Tenure (years)', 0, 10, 5)
    Balance = st.sidebar.number_input('Balance', 0.0, 250000.0, 50000.0)
    NumOfProducts = st.sidebar.number_input('Number of Products', 1, 4, 1)
    HasCrCard = st.sidebar.selectbox('Has Credit Card', (0, 1))
    IsActiveMember = st.sidebar.selectbox('Is Active Member', (0, 1))
    EstimatedSalary = st.sidebar.number_input('Estimated Salary', 0.0, 200000.0, 100000.0)

    data = {'CreditScore': CreditScore,
            'Geography': Geography,
            'Gender': Gender,
            'Age': Age,
            'Tenure': Tenure,
            'Balance': Balance,
            'NumOfProducts': NumOfProducts,
            'HasCrCard': HasCrCard,
            'IsActiveMember': IsActiveMember,
            'EstimatedSalary': EstimatedSalary}
    features = pd.DataFrame(data, index=[0])
    return features

input_df = user_input_features()

# Apply one-hot encoding to the input data
input_df = pd.get_dummies(input_df, columns=['Geography', 'Gender'], drop_first=True)

# Ensure the columns are in the same order as the training data (X_res used for final training)
# And handle potential missing columns if a geography or gender wasn't selected in the input
# You'll need the columns from your X_res dataframe
# Assuming X_res has columns: 'CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'HasCrCard', 'IsActiveMember', 'EstimatedSalary', 'Geography_Germany', 'Geography_Spain', 'Gender_Male'

# Get the column names from your X_res dataframe.
# In a real deployment, you would save and load the column names or the X_res dataframe itself
# For now, I'll manually define them based on the notebook's output
expected_columns = ['CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'HasCrCard', 'IsActiveMember', 'EstimatedSalary', 'Geography_Germany', 'Geography_Spain', 'Gender_Male']

# Reindex the input_df to match the expected columns and fill missing columns with 0
input_df = input_df.reindex(columns=expected_columns, fill_value=0)

# **Important:** If you used StandardScaler, you would apply it here to the numerical columns of input_df
# input_df[['CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'EstimatedSalary']] = sc.transform(input_df[['CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'EstimatedSalary']])


st.subheader('User Input')
st.write(input_df)

# Make prediction
prediction = model.predict(input_df)
prediction_proba = model.predict_proba(input_df)

st.subheader('Prediction')
churn_probability = prediction_proba[0][1]
st.write(f"Churn Probability: {churn_probability:.2f}")

if prediction[0] == 1:
    st.write('Prediction: Churn')
else:
    st.write('Prediction: No Churn')

st.subheader('About')
st.write("This is a simple customer churn prediction application using an XGBoost model.")
