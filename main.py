import streamlit as st



name=st.text_input("Enter your name")
fname=st.text_input("Enter your father's name")
age=st.number_input("Enter your age",min_value=0,max_value=120)
adr=st.text_area("Enter your address")
Class=st.selectbox("Select your class",["1","2","3","4","5","6","7","8","9","10","11","12th"])

button=st.button("Done")

if button:
    st.markdown(f"""
    Name: {name}
    Father Name: {fname}
    Age: {age}"\n"
    Address: {adr}
    Class: {Class}
""")

