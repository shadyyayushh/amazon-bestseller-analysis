
import pandas as pd
from pathlib import Path

from src.data_cleaning import clean_amazon_data


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_PATH = BASE_DIR / "data" / "raw" / "amazon_bestsellers.csv"


def load_amazon_data():
    """
    Load and clean the Amazon bestseller dataset.
    """

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    df = clean_amazon_data(df)

    return df
