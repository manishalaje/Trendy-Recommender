# Trendy Recommender

A Streamlit product-discovery interface with a dark black-and-gold theme. Browse a sample product catalogue, open product detail pages, inspect ratings and customer reviews, and explore other products from the same brand.

## Features

- Responsive four-column product catalogue.
- Product detail view with product image, rating and description.
- Customer review browsing with rating display.
- Brand-based related-product browsing.
- Local CSV-backed product and review data.

## Screenshots

### Product catalogue
![Trendy Recommender — product catalogue](assets/main%20screenshot.png)

### Product detail
![Trendy Recommender — product detail](assets/product%20screenshot%201.png)

![Trendy Recommender — product reviews](assets/product%20screenshot%202.png)

[Open the demo recording](assets/video%20demo.mp4)

## Technology

- Python
- Streamlit
- Pandas

## Run locally

From the repository root:

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
pip install -r requirements.txt
streamlit run notebook/main.py
```

The app reads its data from the repository's `data/` directory. Paths are resolved relative to the project, so the app does not depend on a developer-specific Windows directory.

## Data files

- `data/products.csv` — product metadata, descriptions, ratings and image URLs.
- `data/reviews.csv` — product review records.

The included files are sample project data. Review the source and usage terms of any replacement dataset before redistributing it.

## Scope note

The “You may also like” section currently groups products by brand. It is a related-product browsing feature, not a trained personalized recommendation model.
