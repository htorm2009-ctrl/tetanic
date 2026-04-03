import streamlit as st
import requests

st.title('predict Titanic')


api_url = 'http://127.0.0.1:8000/predict'

p_class = st.number_input('Класс: ', value=0)
gender = st.selectbox('Пол: ', ['female', 'male'])
age = st.number_input('BoзpacT: ', value=0)
sib_sp = st.number_input('Количество родственники: ', value=0)
parch = st.number_input('Количество род: ', value=0)
fare = st.number_input('Стоимость билета: ')
embarked = st. selectbox('nopT: ', [ 'C', 'S' , 'Q' ])

data = {
    "p_class": p_class,
    "gender": gender,
    "age": age,
    "sib_sp": sib_sp,
    "parch": parch,
    "fare": fare,
    "embarked": embarked
}



if st.button("Проверка"):
    try:
        answer = requests.post(api_url, json=data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            price = result.get("writing_score", None)
            st.success(f'Результат: {result.get("result")}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error('Не удалось подключиться к API')
