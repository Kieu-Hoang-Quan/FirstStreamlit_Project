import streamlit as st


def factorial_cal(number: int) -> int:
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result


st.header("The Factorial Calculation")
number = st.number_input("Enter Your Number: ",min_value= 0, step= 1)
st.write(f"The result is: {factorial_cal(number)}")
