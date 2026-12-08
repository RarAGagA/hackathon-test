import streamlit as st

st.title("Моя первая прога")
st.header("Конвертация цен")
price = st.number_input("Цена")
count = st.number_input("Количество")
if st.button("Конвертировать"):
    st.success(f"Итоговая сумма: {price * count}")
