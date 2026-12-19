import streamlit as st
import pandas as pd
import ast
from pathlib import Path

# ------------------ Page Config ------------------
st.set_page_config(page_title="🛍️ Trendy Recommender", layout="wide")

# ------------------ CSS ------------------
st.markdown("""
<style>
body, .stApp { background-color: #0b0b0b; color: #f5c518; font-family: 'Segoe UI', sans-serif; }

.product-card {
    background-color: #1c1c1c;
    border-radius: 15px;
    padding: 10px;
    margin: 10px;
    box-shadow: 0 4px 12px rgba(255,197,24,0.2);
    transition: transform 0.3s, opacity 0.8s ease-in-out;
    text-align: center;
}
.product-card:hover { transform: translateY(-5px) scale(1.05); box-shadow: 0 8px 20px rgba(255,197,24,0.5); }

.star { color: #f5c518; font-size: 16px; }
.horizontal-scroll { display: flex; overflow-x: auto; padding: 10px; scroll-behavior: smooth; }
.horizontal-scroll::-webkit-scrollbar { height: 8px; }
.horizontal-scroll::-webkit-scrollbar-thumb { background: #f5c51888; border-radius: 4px; }

.review-card {
    background-color: #1c1c1c;
    padding: 12px;
    margin-bottom: 12px;
    border-radius: 10px;
    box-shadow: 0 2px 6px rgba(255,197,24,0.3);
}

a img:hover { transform: scale(1.1); transition: transform 0.3s ease-in-out; }

</style>
""", unsafe_allow_html=True)
\r\n# ------------------ Load Data ------------------\r\n
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PRODUCTS_PATH = PROJECT_ROOT / "data" / "products.csv"
REVIEWS_PATH = PROJECT_ROOT / "data" / "reviews.csv"

products = pd.read_csv(PRODUCTS_PATH)
reviews = pd.read_csv(REVIEWS_PATH)

products.columns = products.columns.str.strip()
reviews.columns = reviews.columns.str.strip()
products['asin'] = products['asin'].astype(str).str.strip()

# ------------------ Helper Functions ------------------
def first_image(img_cell):
    if pd.isna(img_cell) or img_cell.strip() == "":
        return "https://via.placeholder.com/150"
    try:
        if img_cell.startswith("[") and img_cell.endswith("]"):
            urls = ast.literal_eval(img_cell)
            return urls[0] if urls else "https://via.placeholder.com/150"
        return img_cell.split(",")[0].strip()
    except:
        return "https://via.placeholder.com/150"

def safe_rating(val):
    try:
        r = float(val)
        return min(max(int(round(r)),0),5)
    except:
        return 0

products['main_image'] = products['all_images'].apply(first_image)

# ------------------ Query Params ------------------
selected_asin = st.experimental_get_query_params().get("product", [None])[0]

# ------------------ Product Detail Page ------------------
if selected_asin:
    selected_asin = selected_asin.strip()
    product_df = products[products['asin']==selected_asin]
    if not product_df.empty:
        product = product_df.iloc[0]

        # Two-column layout
        left_col, right_col = st.columns([1,2])

        with left_col:
            st.image(product['main_image'], width=400)

        with right_col:
            st.markdown(f"## {product['title']}")
            rating = safe_rating(product.get('rating_stars',0))
            st.markdown(f"**Rating:** {'★'*rating + '☆'*(5-rating)}")

            # Description with fallback
            description = product.get('product_description','')
            if not description or str(description).lower() in ['nan','none']:
                description = "No description available."
            with st.expander("Product Description"):
                st.write(description)

            st.markdown("### Reviews")
            product_reviews = reviews[reviews['productASIN'] == selected_asin]
            if product_reviews.empty:
                st.write("No reviews available.")
            else:
                for _, r in product_reviews.iterrows():
                    title_value = r.get("reviewTitle", "")
                    review_title = (
                        "No title"
                        if pd.isna(title_value) or not str(title_value).strip()
                        else str(title_value).strip()
                    )
                    review_value = r.get("cleaned_review_text")
                    if pd.isna(review_value) or not str(review_value).strip():
                        review_value = r.get("reviewText")
                    review_text = "No text" if pd.isna(review_value) else str(review_value)
                    review_rating = safe_rating(r.get('rating',0))

                    # Structured review: split pros/cons
                    main_text, pros, cons = review_text, "", ""
                    review_lower = review_text.lower()
                    if "pro" in review_lower:
                        parts = review_lower.split("pro",1)
                        main_text = parts[0].strip()
                        if "con" in parts[1]:
                            pros, cons = parts[1].split("con",1)
                        else:
                            pros = parts[1]

                    st.markdown(f"""
                    <div class='review-card'>
                        <b>{review_title}</b> <span class='star'>{'★'*review_rating + '☆'*(5-review_rating)}</span><br><br>
                        {main_text.strip()}<br>
                        <b>Pros:</b> {pros.strip()}<br>
                        <b>Cons:</b> {cons.strip()}
                    </div>
                    """, unsafe_allow_html=True)

        st.markdown("[⬅ Back to all products](./)")

# ------------------ Main Product Grid ------------------
else:
    st.markdown("## 🛍️ Products")
    cols = st.columns(4)
    for idx, row in products.iterrows():
        col = cols[idx%4]
        with col:
            img = row['main_image']
            name = row['title'][:40]
            rating = safe_rating(row.get('rating_stars',0))
            stars = '★'*rating + '☆'*(5-rating)
            url = f"?product={row['asin']}"
            st.markdown(f"""
            <div class='product-card'>
                <a href="{url}" target="_blank">
                    <img src="{img}" width="200"/>
                </a>
                <div style='margin-top:5px;'>{name}</div>
                <div class='star'>{stars}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("### ⚡ You may also like")
    for brand in products['brand_name'].dropna().unique():
        brand_products = products[products['brand_name']==brand]
        st.markdown(f"**More from {brand}**")
        st.markdown("<div class='horizontal-scroll'>", unsafe_allow_html=True)
        for _, bprod in brand_products.iterrows():
            img_b = bprod['main_image']
            name_b = bprod['title'][:20]
            rating_b = safe_rating(bprod.get('rating_stars',0))
            stars_b = '★'*rating_b + '☆'*(5-rating_b)
            url_b = f"?product={bprod['asin']}"
            st.markdown(f"""
                <div class='product-card' style='min-width:160px;'>
                    <a href='{url_b}' target="_blank">
                        <img src='{img_b}' style='width:150px; border-radius:10px;'/>
                    </a>
                    <div style='font-size:14px; margin-top:5px;'>{name_b}...</div>
                    <div class='star'>{stars_b}</div>
                </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

