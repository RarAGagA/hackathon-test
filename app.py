import streamlit as st

st.title("Моя первая прога")
st.header("Конвертация цен")
price = st.number_input("Цена")
kolichestvo = st.number_input("Количество")
if st.button("Конвертировать"):
    result = price * kolichestvo
    if result > 1000:
        result = result * 0.9
        st.info("Применена скидка 10%")
    st.success(f"Итоговая сумма: {result}") 

