
import pandas as pd


def get_dataset_summary(df):
    """Return key dataset statistics."""

    return {
        "total_books": len(df),
        "unique_books": df["Name"].nunique(),
        "unique_authors": df["Author"].nunique(),
        "average_rating": round(df["User Rating"].mean(), 2),
        "average_price": round(df["Price"].mean(), 2),
        "total_reviews": int(df["Reviews"].sum()),
        "fiction_books": int((df["Genre"] == "Fiction").sum()),
        "non_fiction_books": int((df["Genre"] == "Non Fiction").sum()),
    }


def get_top_authors(df, limit=10):
    """Find authors with the most bestseller appearances."""

    return (
        df.groupby("Author")
        .size()
        .reset_index(name="Bestseller Count")
        .sort_values("Bestseller Count", ascending=False)
        .head(limit)
    )


def get_genre_distribution(df):
    """Calculate the distribution of book genres."""

    return df["Genre"].value_counts().reset_index(
        name="Book Count"
    ).rename(columns={"index": "Genre"})


def get_yearly_trends(df):
    """Calculate bestseller appearances by year."""

    return (
        df.groupby("Year")
        .size()
        .reset_index(name="Bestseller Count")
        .sort_values("Year")
    )



def get_top_rated_books(df, limit=10):
    """Find the highest-rated distinct books."""

    unique_books = (
        df.sort_values(
            ["User Rating", "Reviews"],
            ascending=[False, False]
        )
        .drop_duplicates(subset=["Name", "Author"])
    )

    return (
        unique_books[
            ["Name", "Author", "User Rating", "Reviews"]
        ]
        .head(limit)
        .reset_index(drop=True)
    )

