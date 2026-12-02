
import pandas as pd

from src.analysis import (
    get_dataset_summary,
    get_top_authors,
    get_genre_distribution,
    get_yearly_trends
)


def sample_data():
    return pd.DataFrame({
        "Name": ["Book A", "Book B", "Book C", "Book D"],
        "Author": ["Author X", "Author Y", "Author X", "Author Z"],
        "User Rating": [4.5, 4.8, 4.2, 4.9],
        "Reviews": [100, 200, 150, 300],
        "Price": [20, 30, 25, 40],
        "Year": [2019, 2019, 2020, 2020],
        "Genre": ["Fiction", "Non Fiction", "Fiction", "Non Fiction"]
    })


def test_dataset_summary():
    df = sample_data()

    summary = get_dataset_summary(df)

    assert summary["total_books"] == 4
    assert summary["unique_authors"] == 3
    assert summary["average_rating"] == 4.6


def test_top_authors():
    df = sample_data()

    result = get_top_authors(df, limit=2)

    assert result.iloc[0]["Author"] == "Author X"
    assert result.iloc[0]["Bestseller Count"] == 2


def test_genre_distribution():
    df = sample_data()

    result = get_genre_distribution(df)

    genre_counts = dict(
        zip(result["Genre"], result["Book Count"])
    )

    assert genre_counts == {
        "Fiction": 2,
        "Non Fiction": 2
    }


def test_yearly_trends():
    df = sample_data()

    result = get_yearly_trends(df)

    assert result["Year"].tolist() == [2019, 2020]
    assert result["Bestseller Count"].tolist() == [2, 2]
