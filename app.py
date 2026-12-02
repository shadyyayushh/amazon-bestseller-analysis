
import streamlit as st
import pandas as pd

from src.data_cleaning import clean_amazon_data
from src.visualizations import (
    genre_pie_chart,
    top_authors_chart,
    yearly_trend_chart,
    price_distribution_chart,
    rating_reviews_chart
)
from src.analysis import get_dataset_summary, get_top_rated_books
from src.data_loader import load_amazon_data

def load_css():
    with open("assets/style.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# Page configuration
st.set_page_config(
    page_title="Amazon Bestseller Analysis",
    page_icon="📚",
    layout="wide"
)

st.set_page_config(
    page_title="Amazon Bestseller Analysis",
    page_icon="📚",
    layout="wide"
)

load_css()

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("data/raw/amazon_bestsellers.csv")
    return clean_amazon_data(df)

@st.cache_data
def get_data():
    return load_amazon_data()

df = get_data()

# Dashboard heading
st.title("📚 Amazon Bestseller Analysis")
st.write(
    "An interactive analysis of Amazon's Top 50 bestselling "
    "books from 2009 to 2019."
)

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

years = sorted(df["Year"].unique())

selected_years = st.sidebar.multiselect(
    "Select Year",
    options=years,
    default=years
)

genres = sorted(df["Genre"].unique())

selected_genres = st.sidebar.multiselect(
    "Select Genre",
    options=genres,
    default=genres
)

min_price = int(df["Price"].min())
max_price = int(df["Price"].max())

selected_price = st.sidebar.slider(
    "Select Price Range (USD)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price)
)

# Apply filters
filtered_df = df[
    (df["Year"].isin(selected_years))
    & (df["Genre"].isin(selected_genres))
    & (df["Price"].between(selected_price[0], selected_price[1]))
]

if filtered_df.empty:
    st.warning("No books match the selected filters.")
    st.stop()

# Summary metrics
summary = get_dataset_summary(filtered_df)

st.subheader("Key Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Entries", summary["total_books"])
col2.metric("Unique Books", summary["unique_books"])
col3.metric("Average Rating", round(summary["average_rating"], 2))
col4.metric("Average Price", f"${summary['average_price']:.2f}")

st.divider()

# Charts
st.subheader("Genre Distribution")
st.plotly_chart(
    genre_pie_chart(filtered_df),
    width="stretch"
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Top Authors")
    st.plotly_chart(
        top_authors_chart(filtered_df),
        width="stretch"
    )

with col2:
    st.subheader("Yearly Bestseller Entries")
    st.plotly_chart(
        yearly_trend_chart(filtered_df),
        width="stretch"
    )

col1, col2 = st.columns(2)

with col1:
    st.subheader("Book Price Distribution")
    st.plotly_chart(
        price_distribution_chart(filtered_df),
        width="stretch"
    )

with col2:
    st.subheader("Ratings vs Reviews")
    st.plotly_chart(
        rating_reviews_chart(filtered_df),
        width="stretch"
    )

st.divider()

# Top-rated books
st.subheader("Top-Rated Books")

top_books = get_top_rated_books(filtered_df, limit=10)

st.dataframe(
    top_books,
    width="stretch",
    hide_index=True
)

st.caption(
    "Dataset: Amazon Top 50 Bestselling Books, 2009–2019. "
    "This is historical dataset analysis, not live Amazon sales data."
)