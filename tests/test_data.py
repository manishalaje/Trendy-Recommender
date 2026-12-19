from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_product_and_review_data_contract():
    products = pd.read_csv(ROOT / "data" / "products.csv")
    reviews = pd.read_csv(ROOT / "data" / "reviews.csv")

    assert not products.empty
    assert not reviews.empty
    assert {"asin", "title", "brand_name", "rating_stars", "all_images", "product_description"} <= set(products.columns)
    assert {"productASIN", "reviewTitle", "rating", "reviewText", "cleaned_review_text"} <= set(reviews.columns)
    assert products["asin"].notna().any()


def test_streamlit_page_executes_without_app_exceptions():
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "notebook" / "main.py"), default_timeout=90).run()
    assert not app.exception
