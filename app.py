
import streamlit as st
import pandas as pd

# Load the Excel file
df = pd.read_excel("Selecties - Alle BUS klanten.xlsx", sheet_name=0, engine="openpyxl")

# Extract the 4-digit postcode from the 'Code' column
df["Postcode4"] = df["Code"].astype(str).str.extract(r"(\d{4})")

# Sidebar: postcode selectie
postcode_selectie = st.sidebar.multiselect(
    "Selecteer één of meerdere 4-cijferige postcodegebieden:",
    options=sorted(df["Postcode4"].dropna().unique())
)

# Filter de klanten op geselecteerde postcodegebieden
if postcode_selectie:
    gefilterd = df[df["Postcode4"].isin(postcode_selectie)]
    st.write(f"### Klanten in postcodegebieden: {', '.join(postcode_selectie)}")
    st.dataframe(gefilterd[["Organisatie", "Plaats", "Code"]])
else:
    st.write("### Selecteer postcodegebieden in de zijbalk om klanten te tonen.")
