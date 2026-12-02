
# 📚 Amazon Bestseller Analysis Dashboard

An interactive data analytics dashboard built using Python, Pandas, Plotly, and Streamlit to explore Amazon's Top 50 bestselling books from 2009 to 2019.

## 🚀 Live Demo

**Try the application here:** [Amazon Bestseller Analysis Dashboard](https://amazon-bestseller-analysis-zuq3e7mui6vuv9z3xunwaq.streamlit.app/)

**Source Code:** [GitHub Repository](https://github.com/shadyyayushh/amazon-bestseller-analysis)

## 🚀 Features

- Interactive dashboard with KPI cards.
- Year, genre, and price-range filters.
- Genre distribution analysis.
- Top authors by bestseller appearances.
- Yearly bestseller trends.
- Book price distribution.
- Ratings vs. reviews analysis.
- Top-rated books table.
- Automated tests using pytest.

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Pytest

## 📂 Project Structure

```text
01_Amazon_Bestseller_Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   └── visualizations.py
│
├── tests/
│   ├── test_analysis.py
│   └── test_data_cleaning.py
│
├── assets/
│   └── style.css
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

1. Clone this repository.

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

5. Place the dataset at:

```text
data/raw/amazon_bestsellers.csv
```

6. Run the application:

```bash
python -m streamlit run app.py
```

## 🧪 Run Tests

```bash
python -m pytest tests/ -v
```

## 📊 Dataset

Amazon Top 50 Bestselling Books 2009–2019.

Source: Kaggle dataset by Sooter Saalu.

This project analyses historical data and does not represent live Amazon sales rankings.



## 📸 Dashboard Preview

### 1. Dashboard Overview
![Dashboard Overview](docs/screenshots/dashboard_overview.png)

### 2. Author and Yearly Trends
![Author and Yearly Trends](docs/screenshots/author_yearly_trends.png)

### 3. Price and Rating Analysis
![Price and Rating Analysis](docs/screenshots/price_rating_analysis.png)

### 4. Top-Rated Books
![Top-Rated Books](docs/screenshots/top_rated_books.png)


## 👨‍💻 Author

Ayush Kushwaha

GitHub: https://github.com/shadyyayushh
