import streamlit as st

st.title("Моя первая прога")
name = st.text_input("Как тебя зовут?")
if st.button("Жми"):
    st.write("Салам,", name)
age = st.slider("Сколько тебе лет?", 10, 60)
st.write("Через 10 лет тебе будет", age + 10)