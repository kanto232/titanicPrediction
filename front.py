import streamlit as st
import requests

st.title('Titanic survival predict')
api_url = 'http://127.0.0.1:8000/predict/'


Pclass = st.selectbox('Класс пассажира', [1, 2, 3], index=2)
Sex = st.selectbox('Пол', ['male', 'female'])
Age = st.number_input('Возраст', min_value=0.0, max_value=100.0, value=30.0, step=0.5)
Fare = st.number_input('Стоимость билета', min_value=0.0, value=50.0, step=1.0)
Embarked = st.selectbox('Порт посадки', ['Q', 'S'])
Embarked_Q = 1 if Embarked == 'Q' else 0
Embarked_S = 1 if Embarked == 'S' else 0

titanic_data = {
    "Pclass": Pclass,
    "Sex": Sex,
    "Age": Age,
    "Fare": Fare,
    "Embarked_Q": Embarked_Q,
    "Embarked_S": Embarked_S
}

if st.button('Проверить выживание'):
    try:
        response = requests.post(api_url, json=titanic_data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            st.subheader('Результат предсказания:')
            st.success(result['Answer'])
        else:
            st.error(f'Ошибка API: {response.status_code}')
    except requests.exceptions.RequestException:
        st.error('Не удалось подключиться к API')