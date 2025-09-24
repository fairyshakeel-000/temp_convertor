import streamlit as st


st.title("Temperature Convertor")
st.write("Enter units for temperature")

units = st.radio("Temperature unit:", ("Celsius" , "Fahrenheit" , "kelvin"))
temp = st.number_input("Enter Temperature")

st.text(f'Enter the temperature {units} is: {temp}')

if st.button('Convert', type="primary"):

    if units == "Celsius":
        fahrenheit = (temp * 9 / 5) + 32
        kelvin = temp + 273.15
        st.text(f'Temperature in Fahrenheit is: {fahrenheit: .2f}')
        st.text(f'Temperature in kelvin is: {kelvin: .2f}')


    elif units == "Fahrenheit":
        celsius = (temp - 32) * 5 / 8
        kelvin = celsius + 273.15
        st.text(f'Temperature in Celsius is: {celsius: .2f}')
        st.text(f'Temperature in kelvin is: {kelvin: .2f}')

    else:
        celsius = temp - 273.15
        fahrenheit = (celsius * 9 / 5) + 32
        st.text(f'Temperature in Celsius is: {celsius: .2f}')
        st.text(f'Temperature in Fahrenheit is: {fahrenheit: .2f}')

