import streamlit as st
import pandas as pd
from st_aggrid import AgGrid, GridOptionsBuilder, GridUpdateMode

# --- PAGE ---
st.set_page_config(layout="wide")
st.title("Product Risk Dashboard")

# --- LOAD DATA ---
df = pd.read_csv("Subset of Fashion_rating.csv")
df.columns = df.columns.str.lower()

df["review_date"] = pd.to_datetime(df["review_date"], errors="coerce")

# убрать пустые отзывы
df = df.dropna(subset=["product_name", "review_date", "review_title", "review_text"])

# --- FILTERS ---
product_type = st.selectbox(
    "Product type",
    ["All", "Clothing", "Footwear", "Accessories", "Jewelry", "Eyewear", "Cosmetics", "Other"]
)

usage_type = st.selectbox(
    "Usage type",
    ["All", "Casual", "Home", "Formal", "Office", "Sport", "Kids", "Luxury"]
)

rating_filter = st.selectbox(
    "Last rating filter",
    ["All", "1–2 (Low)", "3 (Medium)", "4–5 (High)"]
)

# --- FILTER DATA ---
filtered_df = df.copy()

if product_type != "All" and usage_type != "All":
    filtered_df = filtered_df[
        filtered_df["product_category"] == f"{usage_type} {product_type}"
    ]

elif product_type != "All":
    filtered_df = filtered_df[
        filtered_df["product_category"].astype(str).str.endswith(product_type)
    ]

elif usage_type != "All":
    filtered_df = filtered_df[
        filtered_df["product_category"].astype(str).str.startswith(usage_type)
    ]

# --- LAST REVIEW PER PRODUCT ---
filtered_df = filtered_df.sort_values("review_date")
last_df = filtered_df.groupby("product_name", as_index=False).tail(1)

# --- LOWEST RATING PER PRODUCT ---
lowest_df = (
    filtered_df
    .groupby("product_name", as_index=False)["rating"]
    .min()
    .rename(columns={"rating": "lowest_rating"})
)

# --- FINAL TABLE ---
final_df = last_df.merge(lowest_df, on="product_name", how="left")

# --- RATING FILTER ---
if rating_filter == "1–2 (Low)":
    final_df = final_df[final_df["rating"].isin([1, 2])]

elif rating_filter == "3 (Medium)":
    final_df = final_df[final_df["rating"] == 3]

elif rating_filter == "4–5 (High)":
    final_df = final_df[final_df["rating"].isin([4, 5])]

# --- TOP 10 ---
final_df = final_df.sort_values("review_date", ascending=False).head(10)

# --- OUTPUT ---
if final_df.empty:
    st.warning("No products found")

else:
    final_df = final_df.copy()
    final_df["review_date_display"] = final_df["review_date"].dt.strftime("%Y-%m-%d")

    col1, col2 = st.columns([1, 1.3])

    # --- TABLE ---
    with col1:
        st.subheader("Products")

        table_df = final_df[["product_name", "review_date_display"]].copy()
        table_df = table_df.rename(
            columns={
                "product_name": "Product name",
                "review_date_display": "Review date"
            }
        )

        gb = GridOptionsBuilder.from_dataframe(table_df)

        gb.configure_selection(
            selection_mode="single",
            use_checkbox=False
        )

        # 👇 УБИРАЕМ ПУСТОЕ МЕСТО СНИЗУ
        gb.configure_grid_options(domLayout="autoHeight")

        # 👇 делаем аккуратную ширину
        gb.configure_column(
            "Product name",
            width=350,
            wrapText=True,
            autoHeight=True
        )

        gb.configure_column(
            "Review date",
            width=120
        )

        grid_options = gb.build()

        grid_response = AgGrid(
            table_df,
            gridOptions=grid_options,
            update_mode=GridUpdateMode.SELECTION_CHANGED,
            fit_columns_on_grid_load=True,
            allow_unsafe_jscode=True,
            theme="streamlit",
            height=None  # 👈 ключевое: убирает лишнюю высоту
        )

    # --- REVIEW ---
    with col2:
        st.subheader("Review")

        selected = grid_response.get("selected_rows")

        if selected is not None and len(selected) > 0:
            selected_row = pd.DataFrame(selected).iloc[0]
            selected_product = selected_row["Product name"]

            row = final_df[final_df["product_name"] == selected_product].iloc[0]

            st.markdown(f"### {row['review_title']}")
            st.markdown(f"**Product:** {row['product_name']}")
            st.markdown(f"**Date:** {row['review_date'].strftime('%Y-%m-%d')}")
            st.markdown(f"**Rating:** {row['rating']}")

            st.markdown(
                f"""
                <div style="
                    background-color:#f5f5f5;
                    padding:18px;
                    border-radius:10px;
                    line-height:1.6;
                ">
                    {row['review_text']}
                </div>
                """,
                unsafe_allow_html=True
            )

        else:
            st.info("Click a product in the table")
