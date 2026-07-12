import streamlit as st
from datetime import date
st.title("AGE CALCULATOR")
Name=st.text_input("Enter Your name",placeholder="Enter Here")
birth_date =st.date_input(
    "Enter your Date of Birth",
    value=date(1998,10,10),
    min_value=date(1900,1,1),
    max_value=date.today())

cur_date=date.today()


age= cur_date.year-birth_date.year
if(cur_date.month,cur_date.day)<(birth_date.month,birth_date.day):
    cur_age= age-1
else:
    cur_age= age

if Name:
    st.write(f"Hello {Name}, Your Age is {cur_age}")