
import plotly.express as px


def genre_pie_chart(df):
    genre_data = df["Genre"].value_counts().reset_index()
    genre_data.columns = ["Genre", "Count"]

    fig = px.pie(
        genre_data,
        names="Genre",
        values="Count",
        title="Bestseller Distribution by Genre",
        hole=0.45
    )

    fig.update_traces(textinfo="percent+label")

    fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#1e293b",
    plot_bgcolor="#1e293b",
    font=dict(color="#e2e8f0"),
    title_font=dict(color="#f8fafc", size=18),
    margin=dict(l=20, r=20, t=60, b=20)
)

    return fig


def top_authors_chart(df, limit=10):
    author_data = (
        df.groupby("Author")
        .size()
        .reset_index(name="Bestseller Count")
        .sort_values("Bestseller Count", ascending=False)
        .head(limit)
        .sort_values("Bestseller Count")
    )

    fig = px.bar(
        author_data,
        x="Bestseller Count",
        y="Author",
        orientation="h",
        title=f"Top {limit} Authors by Bestseller Appearances",
        text="Bestseller Count"
    )

    fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#1e293b",
    plot_bgcolor="#1e293b",
    font=dict(color="#e2e8f0"),
    title_font=dict(color="#f8fafc", size=18),
    margin=dict(l=20, r=20, t=60, b=20)
)

    return fig


def yearly_trend_chart(df):
    yearly_data = (
        df.groupby("Year")
        .size()
        .reset_index(name="Bestseller Count")
    )

    fig = px.line(
        yearly_data,
        x="Year",
        y="Bestseller Count",
        markers=True,
        title="Bestseller Entries by Year"
    )

    fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#1e293b",
    plot_bgcolor="#1e293b",
    font=dict(color="#e2e8f0"),
    title_font=dict(color="#f8fafc", size=18),
    margin=dict(l=20, r=20, t=60, b=20)
)

    return fig


def price_distribution_chart(df):
    fig = px.histogram(
        df,
        x="Price",
        color="Genre",
        nbins=25,
        title="Book Price Distribution",
        labels={"Price": "Price (USD)"}
    )

    fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#1e293b",
    plot_bgcolor="#1e293b",
    font=dict(color="#e2e8f0"),
    title_font=dict(color="#f8fafc", size=18),
    margin=dict(l=20, r=20, t=60, b=20)
)

    return fig


def rating_reviews_chart(df):
    fig = px.scatter(
        df,
        x="Reviews",
        y="User Rating",
        color="Genre",
        hover_name="Name",
        hover_data=["Author", "Price", "Year"],
        title="Book Ratings vs Number of Reviews",
        log_x=True
    )

    fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#1e293b",
    plot_bgcolor="#1e293b",
    font=dict(color="#e2e8f0"),
    title_font=dict(color="#f8fafc", size=18),
    margin=dict(l=20, r=20, t=60, b=20)
)

    return fig
