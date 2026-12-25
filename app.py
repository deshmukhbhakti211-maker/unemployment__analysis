
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="Unemployment Analysis",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Unemployment Analysis Dashboard")
st.markdown(
    "### Analysis of Unemployment Trends in India"
)

st.write(
    "This dashboard explores unemployment rates, "
    "employment trends and labour participation across India."
)

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("Unemployment in India.csv")
    df.columns = df.columns.str.strip()
    df = df.dropna()
    df["Date"] = pd.to_datetime(
        df["Date"], dayfirst=True
    )
    return df

try:
    df = load_data()

    # Sidebar filters
    st.sidebar.header("Dashboard Filters")

    regions = ["All"] + sorted(df["Region"].unique().tolist())
    selected_region = st.sidebar.selectbox(
        "Select Region", regions
    )

    areas = ["All"] + sorted(df["Area"].unique().tolist())
    selected_area = st.sidebar.selectbox(
        "Select Area", areas
    )

    filtered_df = df.copy()

    if selected_region != "All":
        filtered_df = filtered_df[
            filtered_df["Region"] == selected_region
        ]

    if selected_area != "All":
        filtered_df = filtered_df[
            filtered_df["Area"] == selected_area
        ]

    if filtered_df.empty:
        st.warning("No data available for these filters.")
        st.stop()

    # Key performance indicators
    st.subheader("📌 Key Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Unemployment Rate",
        f"{filtered_df['Estimated Unemployment Rate (%)'].mean():.2f}%"
    )

    col2.metric(
        "Average Employed",
        f"{filtered_df['Estimated Employed'].mean():,.0f}"
    )

    col3.metric(
        "Labour Participation Rate",
        f"{filtered_df['Estimated Labour Participation Rate (%)'].mean():.2f}%"
    )

    st.divider()

    # Graph 1: Unemployment trend
    st.subheader("1. Unemployment Rate Over Time")

    trend = filtered_df.groupby("Date")[
        "Estimated Unemployment Rate (%)"
    ].mean()

    fig1, ax1 = plt.subplots(figsize=(12, 5))
    ax1.plot(trend.index, trend.values, marker="o")
    ax1.set_title("Unemployment Rate in India Over Time")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Unemployment Rate (%)")
    ax1.grid(True)
    plt.xticks(rotation=45)
    st.pyplot(fig1)
    plt.close(fig1)

    # Graph 2: Region-wise unemployment
    st.subheader("2. Region-wise Unemployment Rate")

    region_data = filtered_df.groupby("Region")[
        "Estimated Unemployment Rate (%)"
    ].mean().sort_values(ascending=False)

    fig2, ax2 = plt.subplots(figsize=(12, 6))
    sns.barplot(
        x=region_data.values,
        y=region_data.index,
        ax=ax2
    )
    ax2.set_title("Average Unemployment Rate by Region")
    ax2.set_xlabel("Unemployment Rate (%)")
    ax2.set_ylabel("Region")
    st.pyplot(fig2)
    plt.close(fig2)

    # Graph 3: Area-wise unemployment
    st.subheader("3. Rural vs Urban Unemployment")

    area_data = filtered_df.groupby("Area")[
        "Estimated Unemployment Rate (%)"
    ].mean()

    fig3, ax3 = plt.subplots(figsize=(8, 5))
    area_data.plot(
        kind="bar",
        ax=ax3
    )
    ax3.set_title("Average Unemployment Rate by Area")
    ax3.set_xlabel("Area")
    ax3.set_ylabel("Unemployment Rate (%)")
    ax3.tick_params(axis="x", rotation=0)
    st.pyplot(fig3)
    plt.close(fig3)

    # Graph 4: Labour participation
    st.subheader("4. Labour Participation Rate")

    fig4, ax4 = plt.subplots(figsize=(10, 5))
    sns.scatterplot(
        data=filtered_df,
        x="Estimated Labour Participation Rate (%)",
        y="Estimated Unemployment Rate (%)",
        hue="Area",
        ax=ax4
    )
    ax4.set_title(
        "Labour Participation vs Unemployment Rate"
    )
    st.pyplot(fig4)
    plt.close(fig4)

    # Dataset
    st.subheader("📋 Dataset Preview")
    st.dataframe(filtered_df, use_container_width=True)

    # Download option
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Filtered Dataset",
        csv,
        "unemployment_data.csv",
        "text/csv"
    )

    st.success("Dashboard loaded successfully!")

except FileNotFoundError:
    st.error(
        "Dataset not found. Keep Unemployment in India.csv "
        "in the same folder as app.py."
    )

except Exception as e:
    st.error(f"An error occurred: {e}")
