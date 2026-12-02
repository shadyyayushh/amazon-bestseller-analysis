
import pandas as pd

def clean_amazon_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and validate the Amazon bestseller dataset.
    """

    # Work on a copy to preserve the original dataset
    df = df.copy()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove leading and trailing spaces from text columns
    text_columns = ["Name", "Author", "Genre"]

    for column in text_columns:
        df[column] = df[column].str.strip()

    # Convert numeric columns to appropriate data types
    numeric_columns = [
        "User Rating",
        "Reviews",
        "Price",
        "Year"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Remove records with missing essential values
    required_columns = [
        "Name",
        "Author",
        "User Rating",
        "Reviews",
        "Price",
        "Year",
        "Genre"
    ]

    df = df.dropna(subset=required_columns)

    # Validate business rules
    df = df[
        (df["User Rating"].between(0, 5))
        & (df["Reviews"] >= 0)
        & (df["Price"] >= 0)
        & (df["Year"].between(2009, 2019))
        & (df["Name"] != "")
        & (df["Author"] != "")
    ]

    return df.reset_index(drop=True)