import streamlit as st
from login import validate_login

st.set_page_config(page_title='Login System')
st.title('Login System')
username = st.text_input('Username')
password = st.text_input('Password', type='password')
if st.button('Login'):
    if validate_login(username, password):
        st.success('Login Successful!')
    else:
        st.error('Invalid username or password!')
