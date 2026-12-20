import streamlit as st
import pandas as pd
from database import *


st.title("Financial tracking")
st.caption("Testing streamlit")

df = pd.DataFrame(get_information())
st.write(df)

