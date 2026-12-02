
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CO2 Emissions Dashboard",
    page_icon="🌱",
    layout="wide"
)

# --------------------------------------------------
# STEP 1: DATA LOADING
# --------------------------------------------------

@st.cache_data
def load_data():

    path = (
        Path(__file__).resolve().parent
        / 'data'
        / 'co2_emissions.csv'
    )

    df = pd.read_csv(path)

    df['Date'] = pd.to_datetime(
        df['Year'].astype(str) + '-01-01'
    )

    return df

df = load_data()

# --------------------------------------------------
# STEP 2: DASHBOARD TITLE
# --------------------------------------------------

st.title("🌱 CO2 Emissions Explorer")

st.caption(
    "Source: Our World in Data — CO2 emissions"
)

# --------------------------------------------------
# STEP 3: SIDEBAR FILTERS
# --------------------------------------------------

with st.sidebar:

    st.header("Filters")

    # Region selection
    regions = ['All regions'] + sorted(
        df['Region'].unique()
    )

    selected_region = st.selectbox(
        "Region",
        options=regions
    )

    # Chained country filter
    if selected_region == 'All regions':

        country_options = sorted(
            df['Country'].unique()
        )

    else:

        country_options = sorted(
            df[df['Region'] == selected_region]['Country'].unique()
        )

    selected_countries = st.multiselect(
        "Countries",
        options=country_options,
        default=country_options[:3]
    )

    # Empty selection handling
    if not selected_countries:

        st.warning("Select at least one country.")

        st.stop()

    # Year range slider
    year_range = st.slider(
        "Year range",
        min_value=int(df['Year'].min()),
        max_value=int(df['Year'].max()),
        value=(2000, 2022)
    )

    st.divider()

    # Metric selection
    metric = st.radio(
        "Metric",
        ["Total CO2 (Mt)", "CO2 per capita"]
    )

# --------------------------------------------------
# STEP 4: FILTER DATA
# --------------------------------------------------

filtered = df[
    df['Country'].isin(selected_countries)
]

if selected_region != 'All regions':

    filtered = filtered[
        filtered['Region'] == selected_region
    ]

filtered = filtered[
    (filtered['Year'] >= year_range[0]) &
    (filtered['Year'] <= year_range[1])
]

# Empty data handling
if filtered.empty:

    st.warning("No data for this selection.")

    st.stop()

# --------------------------------------------------
# STEP 5: SELECT METRIC
# --------------------------------------------------

y_col = (
    'CO2_Mt'
    if metric == "Total CO2 (Mt)"
    else 'CO2_per_capita'
)

y_label = (
    'CO2 Emissions (Mt)'
    if y_col == 'CO2_Mt'
    else 'CO2 per Capita'
)

st.caption(
    f"{len(selected_countries)} countries | "
    f"{selected_region} | "
    f"{year_range[0]}–{year_range[1]} | "
    f"{metric}"
)

# --------------------------------------------------
# STEP 6: KPI CALCULATIONS
# --------------------------------------------------

first_year = filtered['Year'].min()

last_year = filtered['Year'].max()

# Total emissions in the first year
total_first = filtered.loc[
    filtered['Year'] == first_year,
    'CO2_Mt'
].sum()

# Total emissions in the last year
total_last = filtered.loc[
    filtered['Year'] == last_year,
    'CO2_Mt'
].sum()

# Percentage change
pct_change = (
    (total_last - total_first) / total_first * 100
    if total_first != 0
    else None
)

# Highest emitting country in the last year
top_row = (
    filtered[filtered['Year'] == last_year]
    .nlargest(1, 'CO2_Mt')
    .iloc[0]
)

# --------------------------------------------------
# STEP 7: DISPLAY KPI ROW
# --------------------------------------------------

k1, k2, k3 = st.columns(3)

k1.metric(
    f"Total CO2 in {last_year}",
    f"{total_last:,.0f} Mt"
)

k2.metric(
    f"Change {first_year}–{last_year}",
    f"{pct_change:+.1f}%"
    if pct_change is not None
    else "n/a"
)

k3.metric(
    f"Highest emitter in {last_year}",
    top_row['Country'],
    f"{top_row['CO2_Mt']:,.0f} Mt",
    delta_color="off"
)

# --------------------------------------------------
# STEP 8: CREATE CHARTS
# --------------------------------------------------

col1, col2 = st.columns(2)

# LINE CHART
with col1:

    fig1 = px.line(
        filtered,
        x='Year',
        y=y_col,
        color='Country',
        labels={y_col: y_label},
        title=f'{metric} over time',
        template='plotly_white',
        hover_name='Country',
        hover_data={'Country': False},
        color_discrete_sequence=px.colors.qualitative.Safe
    )

    fig1.update_layout(
        font=dict(family='Arial'),
        xaxis=dict(title=''),
        showlegend=False
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

# BAR CHART
with col2:

    max_year = filtered['Year'].max()

    latest = (
        filtered[filtered['Year'] == max_year]
        .sort_values(y_col)
    )

    fig2 = px.bar(
        latest,
        x=y_col,
        y='Country',
        orientation='h',
        color_discrete_sequence=['#2E75B6'],
        labels={y_col: y_label},
        title=f"{max_year} ranking",
        template='plotly_white'
    )

    fig2.update_layout(
        font=dict(family='Arial'),
        xaxis=dict(
            range=[0, latest[y_col].max() * 1.15]
        )
    )

    fig2.update_traces(
        marker_line_width=0
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# --------------------------------------------------
# END OF DASHBOARD
# --------------------------------------------------

st.divider()

st.caption(
    "CO2 Emissions Explorer | Built using Streamlit, "
    "Pandas and Plotly"
)