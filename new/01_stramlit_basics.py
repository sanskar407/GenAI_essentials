import streamlit as st
 
 
st.title("Simple Calculator App")
 
st.write("This is a simple calculator app built with Streamlit.")  
 
st.write("You can perform basic arithmetic operations like addition, subtraction, multiplication, and division.")  
 
st.write("Enter two numbers and select an operation to see the result.")    
 
num1 = st.number_input("Enter the first number:", key="num1")
num2 = st.number_input("Enter the second number:", key="num2")
 
operation = st.selectbox("Select an operation:", ["Addition", "Subtraction", "Multiplication", "Division"])
 
 
result = None
 
if operation == "Addition":
    result = num1 + num2    
elif operation == "Subtraction":
    result = num1 - num2    
elif operation == "Multiplication":
    result = num1 * num2    
elif operation == "Division":  
     result = num1 / num2 if num2 != 0 else "Error: Division by zero"  
 
st.write("Result: ", result)