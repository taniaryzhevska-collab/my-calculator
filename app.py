import streamlit as st

st.title("🧮 Мій калькулятор")

st.write("Введіть два числа:")

a = st.number_input("Перше число")
b = st.number_input("Друге число")

operation = st.selectbox(
    "Оберіть дію:",
    ["Додавання +", "Віднімання -",
     "Множення *", "Ділення /"]
)

if st.button("Обчислити"):

    if operation == "Додавання +":
        result = a + b

    elif operation == "Віднімання -":
        result = a - b

    elif operation == "Множення *":
        result = a * b

    elif operation == "Ділення /":
        if b != 0:
            result = a / b
        else:
            st.error("На нуль ділити не можна!")
            result = None

    if result is not None:
        st.success(f"Результат: {result}")