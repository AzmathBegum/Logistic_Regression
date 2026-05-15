import streamlit as st
import joblib   

model = joblib.load('logistic_model.pkl')

st.title('Diabetes Prediction App')
st.write('Enter the details to predict diabetes.')

feature1 = st.number_input('Pregnancies')
feature2 = st.number_input('Glucose')
feature3 = st.number_input('BMI')
feature4 = st.number_input('Age')
feature5 = st.number_input('Diabetes Pedigree Function')

if st.button('Predict'):
    input_data = [[feature1, feature2, feature3, feature4, feature5]]
    prediction = model.predict(input_data)
    
    if prediction[0] == 1:
        st.write('The person is likely to have diabetes.')
    else:
        st.write('The person is unlikely to have diabetes.')