import pandas as pd
import plotly.express as px
import streamlit as st

#load data
@st.cache_data
def load_data():
    df = pd.read_csv('data/Listings.csv')
    df['price'] = df['price'].replace('[\$,]', '', regex=True).astype(float)
    return df

df = load_data()

st.title("Airbnb Market Insights Dashboard")

# Sidebar filters
city_neigh = st.sidebar.selectbox("Select Neighbourhood", sorted(df['neighbourhood_cleansed'].unique()))

filtered_df = df[df['neighbourhood_cleansed'] == city_neigh]

st.subheader(f"Price Distribution in {city_neigh}")
fig = px.histogram(filtered_df, x="price", nbins=50)
st.plotly_chart(fig)

st.subheader("Overall Price by Neighbourhood")
avg_price = df.groupby('neighbourhood_cleansed')['price'].mean().reset_index()
fig2 = px.bar(avg_price, x='neighbourhood_cleansed', y='price')
st.plotly_chart(fig2)