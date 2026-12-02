
import pandas as pd

from src.data_cleaning import clean_amazon_data

def test_clean_amazon_data_removes_duplicates():
    data = {
        "Name": ["Book A", "Book A"],
        "Author": ["Author A", "Author A"],
        "User Rating": [4.5, 4.5],
        "Reviews": [100, 100],
        "Price": [20, 20],
        "Year": [2019, 2019],
        "Genre": ["Fiction", "Fiction"]
    }

    df = pd.DataFrame(data)

    cleaned_df = clean_amazon_data(df)

    assert len(cleaned_df) == 1

def test_clean_amazon_data_removes_invalid_ratings():
    data = {
        "Name": ["Book A", "Book B"],
        "Author": ["Author A", "Author B"],
        "User Rating": [4.5, 6.0],
        "Reviews": [100, 200],
        "Price": [20, 30],
        "Year": [2019, 2018],
        "Genre": ["Fiction", "Non Fiction"]
    }

    df = pd.DataFrame(data)

    cleaned_df = clean_amazon_data(df)

    assert len(cleaned_df) == 1
    assert cleaned_df.iloc[0]["Name"] == "Book A"

def test_clean_amazon_data_removes_extra_spaces():
    data = {
        "Name": ["  Book A  "],
        "Author": ["  Author A  "],
        "User Rating": [4.5],
        "Reviews": [100],
        "Price": [20],
        "Year": [2019],
        "Genre": [" Fiction "]
    }

    df = pd.DataFrame(data)

    cleaned_df = clean_amazon_data(df)

    assert cleaned_df.iloc[0]["Name"] == "Book A"
    assert cleaned_df.iloc[0]["Author"] == "Author A"
    assert cleaned_df.iloc[0]["Genre"] == "Fiction"