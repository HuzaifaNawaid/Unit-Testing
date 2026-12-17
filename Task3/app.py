import streamlit as st
from billing import calculate_amount

st.set_page_config(page_title='Shopping Bill Calculator')
st.title('Shopping Bill Calculator')
price = st.number_input('Product Price (Rs.)', min_value=0.0, value=1000.0)
quantity = st.number_input('Quantity', min_value=1, value=2, step=1)
discount = st.number_input('Discount (%)', min_value=0.0, max_value=100.0, value=10.0)
tax = st.number_input('Tax (%)', min_value=0.0, value=5.0)
if st.button('Calculate Bill'):
    try:
        total = calculate_amount(price, quantity, discount, tax)
        st.success(f'Final Amount: Rs. {total:,.2f}')
    except ValueError as error:
        st.error(str(error))
