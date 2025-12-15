import streamlit as st

num1= st.number_input("number1:",step=1)
num2= st.number_input("number2:",step=1)

methods=st.selectbox("Choose ...",["ADD","SUB","MUL","DIV"])

if st.button("result"):
    if methods =="ADD":
        output= num1+num2
        st.write("ADD")
    elif methods =="SUB":
        output= num1-num2
        st.write("SUB")
    elif methods =="MUL":
        output= num1*num2
        st.write("MUL")
    elif methods =="DIV":
        output= num1/num2
        st.write("DIV")
    st.write("OUTPUT",output)
