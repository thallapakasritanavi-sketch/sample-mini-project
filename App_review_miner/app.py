
import streamlit as st
import pandas as pd
from classifier import classify_reviews

# Page configuration
st.set_page_config(
    page_title="App Review Feature-Request Miner",
    page_icon="📱",
    layout="wide"
)

# Project title
st.title("📱 App Review Feature-Request Miner")

st.write(
    "Analyze app reviews, identify bugs and feature requests, "
    "and build a prioritized product backlog."
)

st.divider()

# Required columns
REQUIRED_COLUMNS = [
    "review_id",
    "app_version",
    "stars",
    "review_date",
    "review_text",
    "device"
]

# CSV Upload
st.header("1. Upload App Reviews")

uploaded_file = st.file_uploader(
    "Choose your app_reviews.csv file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("The uploaded CSV file is empty.")

        else:
            missing_columns = [
                col for col in REQUIRED_COLUMNS
                if col not in df.columns
            ]

            if missing_columns:
                st.error(
                    f"Missing required columns: {missing_columns}"
                )

            else:
                df["stars"] = pd.to_numeric(
                    df["stars"], errors="coerce"
                )

                if (
                    df["stars"].isna().any()
                    or not df["stars"].between(1, 5).all()
                ):
                    st.error(
                        "Stars must contain valid values from 1 to 5."
                    )

                else:
                    st.success(
                        "CSV uploaded and validated successfully!"
                    )

                    # Review Summary
                    st.header("2. Review Summary")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "Total Reviews",
                            len(df)
                        )

                    with col2:
                        st.metric(
                            "Average Rating",
                            round(df["stars"].mean(), 2)
                        )

                    with col3:
                        st.metric(
                            "App Versions",
                            df["app_version"].nunique()
                        )

                    # Review Preview
                    st.header("3. Review Data Preview")

                    st.dataframe(
                        df,
                        use_container_width=True
                    )

                    # Version Comparison
                    st.header(
                        "4. Average Rating by App Version"
                    )

                    version_ratings = (
                        df.groupby("app_version")["stars"]
                        .mean()
                        .reset_index()
                    )

                    version_ratings.columns = [
                        "App Version",
                        "Average Stars"
                    ]

                    st.dataframe(
                        version_ratings,
                        use_container_width=True
                    )

                    st.bar_chart(
                        version_ratings.set_index("App Version")
                    )

                    # AI Classification
                    st.header("5. AI Review Classification")

                    if st.button("Classify App Reviews"):

                        try:
                            reviews = df[
                                ["review_id", "review_text"]
                            ].to_dict(orient="records")

                            with st.spinner(
                                "AI is analyzing reviews..."
                            ):
                                result = classify_reviews(reviews)

                            classification_df = pd.DataFrame(
                                result["classifications"]
                            )

                            st.success(
                                "Classification completed!"
                            )

                            st.dataframe(
                                classification_df,
                                use_container_width=True
                            )

                        except Exception as e:
                            st.error(
                                f"Classification failed: {e}"
                            )

    except Exception as e:
        st.error(f"Unable to read CSV file: {e}")

else:
    st.info(
        "Please upload your app_reviews.csv file to begin."
    )
