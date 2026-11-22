import numpy as np
import pandas as pd
import streamlit as st

# Page Title
st.title("Your Robotic Service App")

# Input Box
serialnumber = st.text_input(
    "Enter the Robotic serial number to know the status",
    ""
)

# Read Excel File
df = pd.read_excel("myserviceexcel.xlsx", engine="openpyxl")

if serialnumber:

    # Search Serial Number
    result = df[df["Serial Number"].astype(str) == serialnumber]

    if not result.empty:

        st.success("Record Found")

        # Show Complete Row
        st.dataframe(result, width=800, height=200)

        # Get First Matching Record
        row = result.iloc[-1]

        st.markdown("## Last Service Status")
         
        st.write("**Last Call Log Date:**", row["Complaint Log Date"])
        st.write("**Product Name:**", row["Product"])
        st.write("**Serial Number:**", row["Serial Number"])
        st.write("**Type of Service Complaint:**", row["Type of Service Complaint"])
        st.write("**Service Description:**", row["Description"])
        st.write("**Customer name:**", row["Customer name"])
        st.write("**Last Status:**", row["Status"])
        st.write("**Compalint Close date:**", row["Complaint Close date"])
        st.write("**Compalint close by Engineer:**", row["Closed by Engineer"])
    else:
        st.error("Serial Number not found")

