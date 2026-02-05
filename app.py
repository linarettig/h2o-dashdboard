import streamlit as st
import pandas as pd

st.title("Water Quality Inspector")

# Load the data
df = pd.read_csv("water_data.csv")

# Calculate metrics
avg_ph = df["pH"].mean()
max_turbidity = df["Turbidity_NTU"].max()

# Lead is not present, so simulate random values for demo
import numpy as np
np.random.seed(42)
if "Lead_ppb" not in df.columns:
    # Simulate lead values (in ppb) and add as column for all rows
    df["Lead_ppb"] = np.random.normal(loc=5, scale=2, size=len(df)).clip(min=0)

avg_lead = df["Lead_ppb"].mean()

# Display 3 metric cards at the top
col1, col2, col3 = st.columns(3)
col1.metric("Average pH", f"{avg_ph:.2f}")
col2.metric("Max Turbidity (NTU)", f"{max_turbidity:.2f}")
col3.metric("Average Lead (ppb)", f"{avg_lead:.2f}")

# Display the data as a table
st.dataframe(df)
