import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="COVID-19 Dashboard",
    page_icon="🦠",
    layout="wide"
)

# ---------------- TITLE ----------------
st.title("🦠 COVID-19 Global Data Dashboard")
st.markdown("Interactive Public Data Visualization using Streamlit")

# ---------------- LOAD DATA ----------------
DATA_URL = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/latest/owid-covid-latest.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_URL)
    return df

df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.header("Filter Data")

countries = sorted(df['location'].dropna().unique())

selected_country = st.sidebar.selectbox(
    "Select Country",
    countries
)

# ---------------- FILTER DATA ----------------
country_df = df[df['location'] == selected_country]

# ---------------- METRICS ----------------
st.subheader(f"📌 COVID-19 Statistics - {selected_country}")

col1, col2, col3 = st.columns(3)

with col1:
    total_cases = int(country_df['total_cases'].fillna(0).values[0])
    st.metric("Total Cases", f"{total_cases:,}")

with col2:
    total_deaths = int(country_df['total_deaths'].fillna(0).values[0])
    st.metric("Total Deaths", f"{total_deaths:,}")

with col3:
    total_vaccinations = int(country_df['total_vaccinations'].fillna(0).values[0])
    st.metric("Vaccinations", f"{total_vaccinations:,}")

# ---------------- BAR CHART ----------------
st.subheader("🌍 Top 10 Countries by Total Cases")

top_cases = (
    df[['location', 'total_cases']]
    .dropna()
    .sort_values(by='total_cases', ascending=False)
    .head(10)
)

fig1 = px.bar(
    top_cases,
    x='location',
    y='total_cases',
    color='location',
    title='Top 10 Countries by COVID Cases',
    text='total_cases'
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------- PIE CHART ----------------
st.subheader("⚠️ Top 10 Countries by Total Deaths")

top_deaths = (
    df[['location', 'total_deaths']]
    .dropna()
    .sort_values(by='total_deaths', ascending=False)
    .head(10)
)

fig2 = px.pie(
    top_deaths,
    names='location',
    values='total_deaths',
    title='Deaths Distribution'
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------- SCATTER PLOT ----------------
st.subheader("📈 Life Expectancy vs Total Cases")

scatter_df = df[
    ['location', 'life_expectancy', 'total_cases']
].dropna()

fig3 = px.scatter(
    scatter_df,
    x='life_expectancy',
    y='total_cases',
    hover_name='location',
    size='total_cases',
    title='Life Expectancy vs COVID Cases'
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------- DATA TABLE ----------------
st.subheader("📄 Dataset Preview")

st.dataframe(df.head(20))

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("Built with Streamlit, Pandas, and Plotly")