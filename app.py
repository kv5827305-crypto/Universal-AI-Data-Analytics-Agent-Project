
import streamlit as st
import pandas as pd
import numpy as np
import re
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects
import plotly.graph_objects as go
import plotly.express as px


st.set_page_config(
    page_title="Universal AI Data Analytics Agent",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* Main ocean background */
.stApp {
    background: linear-gradient(
        135deg,
        #061B33 0%,
        #073B5C 50%,
        #087E8B 100%
    );
    color: #FFFFFF;
}

/* Main content */
.block-container {
    padding-top: 3rem;
    padding-bottom: 2rem;
}

/* Headings */
h1, h2, h3 {
    color: #E0F7FA !important;
    font-family: 'Segoe UI', sans-serif;
}

/* Paragraphs */
p, label, span {
    color: #D6F3F5;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #041526;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #00B4D8, #00D4C8);
    color: #032B3A;
    border: none;
    border-radius: 10px;
    padding: 10px 24px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #90F1E5;
    color: #003344;
    border: none;
    transform: scale(1.03);
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #0B2C45;
    color: white;
    border: 1px solid #00B4D8;
    border-radius: 10px;
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(0, 212, 200, 0.3);
    border-radius: 15px;
    padding: 15px;
}

/* Header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Remove footer */
footer {
    visibility: hidden;
}

/* Ocean Blue uploader */
div[data-testid="stFileUploader"] section {
    background: rgba(8, 47, 76, 0.92) !important;
    border: 2px dashed #00B4D8 !important;
    border-radius: 14px !important;
}

div[data-testid="stFileUploader"] small,
div[data-testid="stFileUploader"] span {
    color: #E0F7FA !important;
}

div[data-testid="stFileUploader"] button {
    background: linear-gradient(90deg, #087E9B, #00B4D8) !important;
    color: #FFFFFF !important;
    border: 1px solid #48CAE4 !important;
    border-radius: 9px !important;
}

/* Ocean Blue dashboard setting selectors */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: linear-gradient(135deg, #082F4C, #0A5275) !important;
    border: 1px solid #48CAE4 !important;
    border-radius: 10px !important;
    box-shadow: 0 4px 14px rgba(0, 180, 216, 0.16);
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] *,
div[data-testid="stSelectbox"] label {
    color: #E0F7FA !important;
}

div[role="listbox"] {
    background: #082F4C !important;
    border: 1px solid #48CAE4 !important;
}

div[role="option"] {
    background: #082F4C !important;
    color: #E0F7FA !important;
}

div[role="option"]:hover {
    background: #087E9B !important;
    color: #FFFFFF !important;
}

/* Ocean Blue info, success, and preview panels */
div[data-testid="stAlert"] {
    background: linear-gradient(135deg, #082F4C, #0A5275) !important;
    border: 1px solid #48CAE4 !important;
    border-radius: 12px !important;
    color: #E0F7FA !important;
    box-shadow: 0 6px 18px rgba(0, 180, 216, 0.14);
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #E0F7FA !important;
}

/* Ocean Blue success notification */
div[data-testid="stAlert"]:has(div[data-testid="stSuccess"]),
div[data-testid="stSuccess"] {
    background: linear-gradient(135deg, #082F4C, #087E9B) !important;
    border: 1px solid #48CAE4 !important;
    border-left: 6px solid #00D4C8 !important;
    border-radius: 12px !important;
    color: #E0F7FA !important;
    box-shadow: 0 6px 18px rgba(0, 180, 216, 0.24);
}

div[data-testid="stSuccess"] *,
div[data-testid="stSuccess"] svg {
    color: #E0F7FA !important;
    fill: #90E0EF !important;
}

div[data-testid="stSuccess"] [data-testid="stMarkdownContainer"],
div[data-testid="stSuccess"] [data-testid="stMarkdownContainer"] p {
    color: #000000 !important;
    font-weight: 600;
}

div[data-testid="stDataFrame"] {
    background: rgba(8, 47, 76, 0.92) !important;
    border: 1px solid #48CAE4 !important;
    border-radius: 12px !important;
    box-shadow: 0 8px 22px rgba(0, 20, 40, 0.28);
    overflow: hidden;
}

div[data-testid="stExpander"] {
    background: rgba(8, 47, 76, 0.88) !important;
    border: 1px solid #48CAE4 !important;
    border-radius: 12px !important;
}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary * {
    color: #E0F7FA !important;
}

</style>
""", unsafe_allow_html=True)

# Homepage
st.markdown("""
<h1 style='text-align:center; font-size:48px;'>
    🌊 Welcome to Your AI Agent
</h1>

<p style='text-align:center; font-size:18px;'>
    Your intelligent assistant, powered by AI.
</p>
""", unsafe_allow_html=True)




st.markdown("""
<style>

/* ANIMATED OCEAN BACKGROUND */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(
        125deg,
        #061b36,
        #073b59,
        #086b80,
        #052c49
    );
    background-size: 300% 300%;
    animation: oceanMove 18s ease infinite;
}

@keyframes oceanMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* PAGE ANIMATION */
@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* FULL WIDTH DASHBOARD */
.main .block-container {
    max-width: 100% !important;
    width: 100% !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    padding-top: 1.5rem !important;
}

/* FULL WIDTH CHARTS */
[data-testid="stPlotlyChart"],
[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"] {
    width: 100% !important;
}

/* REMOVE UNNECESSARY CENTERING */
[data-testid="stHorizontalBlock"] {
    width: 100% !important;
    justify-content: flex-start !important;
}
/* HEADER */
.hero {
    text-align: center;
    padding: 25px;
    margin-bottom: 30px;
    border-radius: 20px;
    background: rgba(8, 44, 72, 0.55);
    border: 1px solid rgba(40, 220, 255, 0.35);
    box-shadow: 0 8px 35px rgba(0, 210, 255, 0.12);
    animation: fadeUp 1s ease-out;
}

.hero h1 {
    color: #e4fbff;
    font-size: 40px;
    font-weight: 800;
}

.hero p {
    color: #a9dce8;
    font-size: 17px;
}

.hero-tag {
    color: #36e2ff;
    letter-spacing: 3px;
    font-size: 12px;
    font-weight: bold;
}

/* UPLOAD AREA */
[data-testid="stFileUploader"] section,
[data-testid="stFileUploaderDropzone"] {
    background: rgba(4, 35, 60, 0.75) !important;
    border: 1px dashed #20dafa !important;
    border-radius: 15px !important;
    transition: all 0.3s ease !important;
}

[data-testid="stFileUploader"] section:hover,
[data-testid="stFileUploaderDropzone"]:hover {
    border-color: #ffffff !important;
    box-shadow: 0 0 18px rgba(0, 220, 255, 0.35);
}

.success-message {
    background-color: #d1fae5;
    color: #065f46;
    padding: 15px;
    border-radius: 10px;
    font-weight: 600;
    border: 1px solid #a7f3d0;
}

[data-testid="stAlert"] p {
    color: #e5fbff !important;
}

/* BUTTONS */
.stButton > button {
    background: linear-gradient(100deg, #00a8cc, #087fba);
    color: white;
    border: 1px solid #38dcf5;
    border-radius: 10px;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 18px rgba(0, 220, 255, 0.45);
    border-color: white;
}

/* DASHBOARD METRIC CARDS */
[data-testid="stMetric"] {
    background: rgba(7, 48, 75, 0.75);
    padding: 18px;
    border: 1px solid rgba(40, 210, 240, 0.3);
    border-radius: 15px;
    transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(0, 220, 255, 0.2);
}

/* TABS */
[data-testid="stTabs"] button {
    color: #d4f7ff;
    transition: all 0.25s ease;
}

[data-testid="stTabs"] button:hover {
    color: #39e5ff;
}

/* SELECTBOX */
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    border-radius: 9px;
}

h1, h2, h3, h4, p, label {
    color: #e4f8ff;
}



</style>

""", unsafe_allow_html=True)


# ---------------- COLUMN AUTO DETECTION ----------------

def find_column(columns, keywords):
    normalized = {
        col: re.sub(r"[^a-z0-9]", "", str(col).lower())
        for col in columns
    }

    # Exact match
    for keyword in keywords:
        key = re.sub(r"[^a-z0-9]", "", keyword.lower())
        for col, name in normalized.items():
            if name == key:
                return col

    # Partial match
    for keyword in keywords:
        key = re.sub(r"[^a-z0-9]", "", keyword.lower())
        for col, name in normalized.items():
            if key in name:
                return col

    return None


def select_column(label, choices, detected, key):
    options = ["Auto-detect", "None"] + choices

    selected = st.selectbox(
        label,
        options,
        key=key,
        help=(
            f"Auto-detected: {detected}"
            if detected in choices
            else "No matching column was auto-detected."
        )
    )

    if detected in choices:
        st.caption(f"Auto-detected: {detected}")
    else:
        st.caption("Auto-detected: None")

    if selected == "Auto-detect":
        return detected if detected in choices else None

    if selected == "None":
        return None

    return selected


# ---------------- MAIN APP ----------------

st.title("📊 Universal AI Data Analytics Agent")

st.write(
    "Upload your dataset and automatically generate "
    "a dashboard, insights and data quality report."
)

uploaded_file = st.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xlsx"]
)


if uploaded_file is not None:

    try:
        # Read dataset
        uploaded_file.seek(0)

        if uploaded_file.name.endswith(".csv"):
            try:
                df = pd.read_csv(uploaded_file)
            except UnicodeDecodeError:
                uploaded_file.seek(0)
                df = pd.read_csv(uploaded_file, encoding="latin-1")
        else:
            df = pd.read_excel(uploaded_file)

        # Reset cleaned data when a new file is uploaded
        file_key = f"{uploaded_file.name}_{uploaded_file.size}"

        if st.session_state.get("file_key") != file_key:
            st.session_state["file_key"] = file_key
            st.session_state.pop("clean_df", None)

        st.markdown("""
<div style="
    background: linear-gradient(135deg, #082F4C, #087E9B);
    border: 1px solid #48CAE4;
    border-left: 6px solid #00D4C8;
    border-radius: 12px;
    padding: 14px 18px;
    color: #E0F7FA;
    font-weight: 600;
    margin: 10px 0;
">
    ✅ Dataset uploaded successfully!
</div>
""", unsafe_allow_html=True)

        # ---------------- TABS ----------------

        dashboard_tab, preview_tab, quality_tab, cleaning_tab = st.tabs([
            "📊 Dashboard",
            "📋 Data Preview",
            "🔍 Data Quality",
            "🧹 Data Cleaning"
        ])

        # ---------------- DASHBOARD ----------------

        with dashboard_tab:

            st.header("📊 Automatic Business Dashboard")

            clean_df = st.session_state.get("clean_df")

            if clean_df is not None:
                use_cleaned = st.checkbox(
                    "Use cleaned dataset in dashboard",
                    value=True
                )
            else:
                use_cleaned = False

            dashboard_df = (
                clean_df if use_cleaned and clean_df is not None else df
            )

            numeric_columns = dashboard_df.select_dtypes(
                include=np.number
            ).columns.tolist()

            category_columns = dashboard_df.select_dtypes(
                include=["object", "category", "bool"]
            ).columns.tolist()

            customer_detected = find_column(
                dashboard_df.columns,
                ["CustomerID", "Customer ID", "Client ID", "User ID"]
            )

            revenue_detected = find_column(
                numeric_columns,
                [
                    "Revenue", "Sales", "Total Spend",
                    "Amount", "Total Amount",
                    "Purchase Amount", "Income"
                ]
            )

            date_detected = find_column(
                dashboard_df.columns,
                [
                    "Date", "Order Date", "Transaction Date",
                    "Created At", "Timestamp"
                ]
            )

            if date_detected is None:
                for col in dashboard_df.columns:
                    if pd.api.types.is_datetime64_any_dtype(
                        dashboard_df[col]
                    ):
                        date_detected = col
                        break

            category_detected = find_column(
                category_columns,
                [
                    "Gender", "Region", "Category",
                    "Segment", "Product", "City",
                    "Payment Method"
                ]
            )

            # Dashboard column settings
            st.subheader("⚙️ Dashboard Settings")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                customer_col = select_column(
                    "Customer ID Column",
                    dashboard_df.columns.tolist(),
                    customer_detected,
                    "customer_column"
                )

            with col2:
                revenue_col = select_column(
                    "Revenue / Amount Column",
                    numeric_columns,
                    revenue_detected,
                    "revenue_column"
                )

            with col3:
                date_col = select_column(
                    "Date Column",
                    dashboard_df.columns.tolist(),
                    date_detected,
                    "date_column"
                )

            with col4:
                category_col = select_column(
                    "Category Column",
                    category_columns,
                    category_detected,
                    "category_column"
                )

            st.divider()

            # ---------------- KPI METRICS ----------------

            st.subheader("📈 Business Overview")

            if customer_col:
                total_customers = dashboard_df[
                    customer_col
                ].nunique()
            else:
                total_customers = len(dashboard_df)

            total_records = len(dashboard_df)

            if revenue_col:
                total_revenue = pd.to_numeric(
                    dashboard_df[revenue_col],
                    errors="coerce"
                ).sum()

                average_revenue = (
                    total_revenue / total_records
                    if total_records > 0 else 0
                )
            else:
                total_revenue = None
                average_revenue = None

            # Detect churn column
            churn_col = find_column(
                dashboard_df.columns,
                ["Churn"]
            )

            churn_rate = None

            if churn_col:
                churn_values = (
                    dashboard_df[churn_col]
                    .dropna()
                    .astype(str)
                    .str.strip()
                    .str.lower()
                )

                churn_mapping = {
                    "1": 1,
                    "0": 0,
                    "yes": 1,
                    "no": 0,
                    "true": 1,
                    "false": 0,
                    "churned": 1,
                    "not churned": 0
                }

                mapped_values = churn_values.map(churn_mapping).dropna()

                if len(mapped_values) > 0:
                    churn_rate = mapped_values.mean() * 100

            if churn_rate is not None:
                metrics = st.columns(5)
            else:
                metrics = st.columns(4)

            metrics[0].metric(
                "Total Customers",
                f"{total_customers:,}"
            )

            metrics[1].metric(
                "Total Revenue",
                f"₹{total_revenue / 1_000_000:,.2f}M"
                if total_revenue is not None else "Not detected"
            )

            metrics[2].metric(
                "Total Records",
                f"{total_records:,}"
            )

            metrics[3].metric(
                "Average Revenue",
                f"₹{average_revenue / 1_000_000:,.2f}M"
                if average_revenue is not None else "Not detected"
            )

            if churn_rate is not None:
                metrics[4].metric(
                    "Churn Rate",
                    f"{churn_rate:.2f}%"
                )

            if not customer_col:
                st.caption(
                    "Customer ID column not detected. "
                    "Total Customers is currently using row count."
                )

            if not revenue_col:
                st.info(
                    "Revenue column not detected. "
                    "Select a numeric amount column in Dashboard Settings."
                )

            # ---------------- CHARTS ----------------

            st.divider()
            st.header("📊 Data Visualizations")

            show_chart_values = st.checkbox(
                "Show chart values on charts",
                value=True,
                key="show_chart_values",
                help="Turn this off to hide labels while keeping the chart columns visible."
            )

            def ocean_chart_layout(fig, title):
                fig.update_layout(
                    title={"text": title, "x": 0.5, "xanchor": "center"},
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font={"color": "#E0F7FA"},
                    title_font={"color": "#E0F7FA", "size": 18},
                    hoverlabel={
                        "bgcolor": "#082F4C",
                        "bordercolor": "#48CAE4",
                        "font": {"color": "#E0F7FA"}
                    },
                    margin={"l": 55, "r": 25, "t": 55, "b": 55}
                )
                fig.update_xaxes(
                    gridcolor="rgba(144,224,239,0.12)",
                    linecolor="rgba(72,202,228,0.35)",
                    tickcolor="#48CAE4",
                    color="#D6F3F5"
                )
                fig.update_yaxes(
                    gridcolor="rgba(144,224,239,0.18)",
                    linecolor="rgba(72,202,228,0.35)",
                    tickcolor="#48CAE4",
                    color="#D6F3F5"
                )
                return fig

            def style_transparent_chart(ax, title):
                ax.set_facecolor("none")
                ax.set_title(title, color="#E0F7FA", pad=12)
                ax.grid(axis="y", color="#90E0EF", alpha=0.18)
                ax.tick_params(colors="#D6F3F5")
                ax.xaxis.label.set_color("#D6F3F5")
                ax.yaxis.label.set_color("#D6F3F5")

                for spine in ax.spines.values():
                    spine.set_color("#48CAE4")
                    spine.set_alpha(0.35)

            def draw_shadow_bars(ax, labels, values, title, label_prefix="", label_suffix=""):
                bars = ax.bar(
                    labels,
                    values,
                    color="#00B4D8",
                    edgecolor="#90E0EF",
                    linewidth=1.2,
                    alpha=0.88
                )

                for bar in bars:
                    bar.set_path_effects([
                        path_effects.withSimplePatchShadow(
                            offset=(3, -3),
                            shadow_rgbFace=(0.0, 0.078, 0.157, 0.42)
                        )
                    ])

                style_transparent_chart(ax, title)
                ax.tick_params(axis="x", labelrotation=35)

                if show_chart_values:
                    ax.bar_label(
                        bars,
                        fmt=lambda value: f"{label_prefix}{value:,.1f}{label_suffix}".replace(".0", ""),
                        padding=5,
                        color="#E0F7FA",
                        fontsize=8
                    )

            chart_col1, chart_col2 = st.columns(2)

            # Category chart
            with chart_col1:

                if category_col:
                    st.subheader("Records by Category")

                    category_counts = (
                        dashboard_df[category_col]
                        .fillna("Missing")
                        .astype(str)
                        .value_counts()
                        .head(10)
                    )

                    fig = go.Figure(go.Bar(
                        x=category_counts.index.astype(str),
                        y=category_counts.values,
                        marker={
                            "color": "#00B4D8",
                            "line": {"color": "#90E0EF", "width": 1}
                        },
                        text=(
                            [f"{value:,.0f}" for value in category_counts.values]
                            if show_chart_values else None
                        ),
                        textposition="outside",
                        hovertemplate="<b>%{x}</b><br>Records: %{y:,.0f}<extra></extra>"
                    ))
                    ocean_chart_layout(fig, "Records by Category")
                    fig.update_xaxes(title_text=category_col)
                    fig.update_yaxes(title_text="Records")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("Select a category column to view this chart.")

            # Revenue by category
            with chart_col2:

                if category_col and revenue_col:
                    st.subheader("Revenue by Category")

                    temp = dashboard_df[
                        [category_col, revenue_col]
                    ].copy()

                    temp[revenue_col] = pd.to_numeric(
                        temp[revenue_col],
                        errors="coerce"
                    )

                    revenue_by_category = (
                        temp.groupby(
                            category_col,
                            dropna=False
                        )[revenue_col]
                        .sum()
                        .nlargest(10)
                        .sort_values()
                    )

                    revenue_millions = revenue_by_category.values / 1_000_000
                    fig = go.Figure(go.Bar(
                        x=revenue_by_category.index.astype(str),
                        y=revenue_millions,
                        marker={
                            "color": "#00B4D8",
                            "line": {"color": "#90E0EF", "width": 1}
                        },
                        text=(
                            [f"₹{value:,.2f}M" for value in revenue_millions]
                            if show_chart_values else None
                        ),
                        textposition="outside",
                        hovertemplate="<b>%{x}</b><br>Revenue: ₹%{y:,.2f}M<extra></extra>"
                    ))
                    ocean_chart_layout(fig, "Revenue by Category")
                    fig.update_xaxes(title_text=category_col)
                    fig.update_yaxes(title_text="Revenue (Million ₹)")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info(
                        "Select both category and revenue columns "
                        "to view revenue by category."
                    )

            # Date trend
            if date_col:

                st.subheader("📅 Monthly Trend")

                trend_data = dashboard_df.copy()

                trend_data["_date"] = pd.to_datetime(
                    trend_data[date_col],
                    errors="coerce"
                )

                trend_data = trend_data.dropna(subset=["_date"])

                if not trend_data.empty:

                    trend_data = trend_data.set_index("_date")

                    if revenue_col:
                        trend_data["_value"] = pd.to_numeric(
                            trend_data[revenue_col],
                            errors="coerce"
                        )

                        monthly_trend = (
                            trend_data["_value"]
                            .resample("MS")
                            .sum()
                        )

                        fig = go.Figure(go.Scatter(
                            x=monthly_trend.index,
                            y=monthly_trend.values / 1_000_000,
                            mode="lines+markers",
                            line={"color": "#48CAE4", "width": 3},
                            marker={
                                "color": "#90E0EF",
                                "size": 8,
                                "line": {"color": "#023E8A", "width": 1}
                            },
                            fill="tozeroy",
                            fillcolor="rgba(0,180,216,0.12)",
                            hovertemplate="<b>%{x|%b %Y}</b><br>Revenue: ₹%{y:,.2f}M<extra></extra>"
                        ))
                        ocean_chart_layout(fig, "Monthly Revenue")
                        fig.update_xaxes(title_text="Month")
                        fig.update_yaxes(title_text="Revenue (Million ₹)")
                        st.plotly_chart(fig, use_container_width=True)

                    else:
                        monthly_trend = (
                            trend_data
                            .resample("MS")
                            .size()
                        )

                        fig = go.Figure(go.Scatter(
                            x=monthly_trend.index,
                            y=monthly_trend.values,
                            mode="lines+markers",
                            line={"color": "#48CAE4", "width": 3},
                            marker={
                                "color": "#90E0EF",
                                "size": 8,
                                "line": {"color": "#023E8A", "width": 1}
                            },
                            fill="tozeroy",
                            fillcolor="rgba(0,180,216,0.12)",
                            hovertemplate="<b>%{x|%b %Y}</b><br>Records: %{y:,.0f}<extra></extra>"
                        ))
                        ocean_chart_layout(fig, "Monthly Records")
                        fig.update_xaxes(title_text="Month")
                        fig.update_yaxes(title_text="Records")
                        st.plotly_chart(fig, use_container_width=True)

                else:
                    st.info("No valid dates found in the selected column.")

            # Numeric distribution
            if numeric_columns:

                st.subheader("📉 Numeric Data Distribution")

                distribution_col = st.selectbox(
                    "Select numeric column",
                    numeric_columns,
                    key="distribution_column"
                )

                values = pd.to_numeric(
                    dashboard_df[distribution_col],
                    errors="coerce"
                ).dropna()

                if not values.empty:

                    counts, bins = np.histogram(
                        values,
                        bins=10
                    )

                    labels = [
                        f"{bins[i]:.2f} - {bins[i + 1]:.2f}"
                        for i in range(len(counts))
                    ]

                    distribution = pd.DataFrame(
                        {"Frequency": counts},
                        index=labels
                    )

                    fig = go.Figure(go.Bar(
                        x=labels,
                        y=counts,
                        marker={
                            "color": "#00B4D8",
                            "line": {"color": "#90E0EF", "width": 1}
                        },
                        text=(
                            [str(count) for count in counts]
                            if show_chart_values else None
                        ),
                        textposition="outside",
                        hovertemplate="<b>%{x}</b><br>Frequency: %{y:,.0f}<extra></extra>"
                    ))
                    ocean_chart_layout(fig, "Numeric Data Distribution")
                    fig.update_xaxes(title_text=distribution_col)
                    fig.update_yaxes(title_text="Frequency")
                    st.plotly_chart(fig, use_container_width=True)

            # ---------------- AUTOMATIC INSIGHTS ----------------

            st.divider()
            st.header("💡 Automatic Insights")

            st.write(
                f"• Your dataset contains **{total_records:,} records** "
                f"and **{dashboard_df.shape[1]} columns**."
            )

            if customer_col:
                st.write(
                    f"• Total unique customers: **{total_customers:,}**."
                )

            if revenue_col:
                st.write(
                    f"• Total revenue / spend: "
                    f"**₹{total_revenue / 1_000_000:,.2f}M**."
                )

                st.write(
                    f"• Average revenue per record: "
                    f"**₹{average_revenue / 1_000_000:,.2f}M**."
                )

            if category_col:
                top_category = (
                    dashboard_df[category_col]
                    .fillna("Missing")
                    .astype(str)
                    .value_counts()
                )

                if not top_category.empty:
                    st.write(
                        f"• Most common category: "
                        f"**{top_category.index[0]}** "
                        f"({top_category.iloc[0]:,} records)."
                    )

            if churn_rate is not None:
                st.write(
                    f"• Overall customer churn rate: "
                    f"**{churn_rate:.2f}%**."
                )

            st.write(
                f"• Missing values: "
                f"**{dashboard_df.isnull().sum().sum():,}**."
            )


            # ---------------- CUSTOM CHART BUILDER ----------------

            st.divider()
            st.header("🎨 Create Your Own Chart")

            st.write(
                "Choose a chart type and select the columns "
                "you want to visualize."
            )

            chart_types = [
                "Bar Chart",
                "Line Chart",
                "Scatter Plot",
                "Pie Chart",
                "Histogram",
                "Box Plot"
            ]

            all_columns = dashboard_df.columns.tolist()

            # Choose layout
            chart_layout = st.radio(
                "Choose Chart Layout",
                ["Single Chart", "Two Charts (Subplots)"],
                horizontal=True,
                key="custom_chart_layout"
            )

            # Chart settings
            def get_chart_config(prefix, heading):

                st.subheader(heading)

                chart_type = st.selectbox(
                    "Select Chart Type",
                    chart_types,
                    key=f"{prefix}_type"
                )

                x_col = None
                y_col = None
                aggregation = "Sum"

                if chart_type == "Scatter Plot":

                    if len(numeric_columns) < 2:
                        st.warning(
                            "Scatter Plot requires at least "
                            "two numeric columns."
                        )
                        return None

                    x_col = st.selectbox(
                        "Select X-Axis",
                        numeric_columns,
                        key=f"{prefix}_x"
                    )

                    y_col = st.selectbox(
                        "Select Y-Axis",
                        numeric_columns,
                        index=1,
                        key=f"{prefix}_y"
                    )

                elif chart_type in ["Histogram", "Box Plot"]:

                    if not numeric_columns:
                        st.warning(
                            "This chart requires a numeric column."
                        )
                        return None

                    x_col = st.selectbox(
                        "Select Numeric Column",
                        numeric_columns,
                        key=f"{prefix}_x"
                    )

                else:

                    x_col = st.selectbox(
                        "Select Category / X-Axis",
                        all_columns,
                        key=f"{prefix}_x"
                    )

                    value_options = ["Count of Rows"] + numeric_columns

                    y_col = st.selectbox(
                        "Select Value / Y-Axis",
                        value_options,
                        key=f"{prefix}_y"
                    )

                    if y_col != "Count of Rows":
                        aggregation = st.selectbox(
                            "Choose Aggregation",
                            ["Sum", "Mean"],
                            key=f"{prefix}_aggregation"
                        )

                return {
                    "type": chart_type,
                    "x": x_col,
                    "y": y_col,
                    "aggregation": aggregation
                }

            # Draw selected chart

            



            def draw_custom_chart(config):
                chart_type = config["type"]
                x_col = config["x"]
                y_col = config["y"]
                aggregation = config["aggregation"]

                if chart_type == "Scatter Plot":
                    temp = dashboard_df[[x_col, y_col]].copy()
                    temp[x_col] = pd.to_numeric(temp[x_col], errors="coerce")
                    temp[y_col] = pd.to_numeric(temp[y_col], errors="coerce")
                    temp = temp.dropna()
                    if temp.empty:
                        raise ValueError("No valid numeric data available.")

                    fig = go.Figure(go.Scatter(
                        x=temp[x_col],
                        y=temp[y_col],
                        mode="markers",
                        marker={
                            "size": 9,
                            "color": "#48CAE4",
                            "line": {"color": "#90E0EF", "width": 1}
                        },
                        hovertemplate=f"<b>{x_col}: %{{x}}</b><br>{y_col}: %{{y}}<extra></extra>"
                    ))
                    fig.update_xaxes(title_text=x_col)
                    fig.update_yaxes(title_text=y_col)

                elif chart_type == "Histogram":
                    values = pd.to_numeric(dashboard_df[x_col], errors="coerce").dropna()
                    if values.empty:
                        raise ValueError("No valid data available.")

                    fig = go.Figure(go.Histogram(
                        x=values,
                        nbinsx=15,
                        marker={
                            "color": "#00B4D8",
                            "line": {"color": "#90E0EF", "width": 1}
                        },
                        hovertemplate=f"<b>{x_col}: %{{x}}</b><br>Frequency: %{{y}}<extra></extra>"
                    ))
                    fig.update_xaxes(title_text=x_col)
                    fig.update_yaxes(title_text="Frequency")

                elif chart_type == "Box Plot":
                    values = pd.to_numeric(dashboard_df[x_col], errors="coerce").dropna()
                    if values.empty:
                        raise ValueError("No valid data available.")

                    fig = go.Figure(go.Box(
                        y=values,
                        name=x_col,
                        marker={"color": "#48CAE4"},
                        line={"color": "#90E0EF"},
                        boxpoints="outliers",
                        hovertemplate=f"<b>{x_col}</b><br>Value: %{{y}}<extra></extra>"
                    ))
                    fig.update_yaxes(title_text=x_col)

                else:
                    if y_col == "Count of Rows":
                        series = dashboard_df[x_col].fillna("Missing").astype(str).value_counts()
                    else:
                        temp = dashboard_df[[x_col, y_col]].copy()
                        temp[x_col] = temp[x_col].fillna("Missing").astype(str)
                        temp[y_col] = pd.to_numeric(temp[y_col], errors="coerce")
                        temp = temp.dropna(subset=[y_col])
                        series = temp.groupby(x_col)[y_col].agg(
                            "sum" if aggregation == "Sum" else "mean"
                        )

                    if series.empty:
                        raise ValueError("No valid data available.")

                    labels = series.index.astype(str)

                    if chart_type == "Pie Chart":
                        series = series[series > 0].nlargest(8)
                        if series.empty:
                            raise ValueError("Pie chart needs positive values.")

                        fig = go.Figure(go.Pie(
                            labels=series.index.astype(str),
                            values=series.values,
                            hole=0,
                            marker={"colors": ["#00B4D8", "#48CAE4", "#90E0EF", "#0077B6", "#023E8A", "#ADE8F4", "#0096C7", "#CAF0F8"]},
                            textinfo="percent" if show_chart_values else "none",
                            hovertemplate="<b>%{label}</b><br>Value: %{value:,.2f}<br>Share: %{percent}<extra></extra>"
                        ))

                    elif chart_type == "Bar Chart":
                        series = series.nlargest(20)
                        fig = go.Figure(go.Bar(
                            x=series.index.astype(str),
                            y=series.values,
                            marker={
                                "color": "#00B4D8",
                                "line": {"color": "#90E0EF", "width": 1}
                            },
                            text=[
                                f"{value:,.1f}" for value in series.values
                            ] if show_chart_values else None,
                            textposition="outside",
                            hovertemplate="<b>%{x}</b><br>Value: %{y:,.2f}<extra></extra>"
                        ))
                        fig.update_xaxes(title_text=x_col)
                        fig.update_yaxes(title_text=y_col)

                    else:
                        series = series.sort_index().head(100)
                        fig = go.Figure(go.Scatter(
                            x=series.index.astype(str),
                            y=series.values,
                            mode="lines+markers",
                            line={"color": "#48CAE4", "width": 3},
                            marker={
                                "color": "#90E0EF",
                                "size": 8,
                                "line": {"color": "#023E8A", "width": 1}
                            },
                            hovertemplate="<b>%{x}</b><br>Value: %{y:,.2f}<extra></extra>"
                        ))
                        fig.update_xaxes(title_text=x_col)
                        fig.update_yaxes(title_text=y_col)

                return ocean_chart_layout(fig, chart_type)

            # ---------------- SINGLE CHART ----------------

            if chart_layout == "Single Chart":

                with st.expander(
                    "⚙️ Configure Your Chart",
                    expanded=True
                ):

                    config = get_chart_config(
                        "single",
                        "Chart Settings"
                    )

                if st.button(
                    "🚀 Generate Chart",
                    key="generate_single_chart"
                ):

                    if config:

                        try:
                            fig = draw_custom_chart(config)
                            st.plotly_chart(fig, use_container_width=True)
                            st.markdown("""
<div style="
    background: linear-gradient(135deg, #082F4C, #087E9B);
    border: 1px solid #48CAE4;
    border-left: 6px solid #00B4D8;
    border-radius: 12px;
    padding: 14px 18px;
    color: #E0F7FA;
    font-weight: 600;
    margin: 10px 0;
">
    ✅ Chart generated successfully!
</div>
""", unsafe_allow_html=True)

                        except Exception as e:
                            st.error(f"Chart Error: {e}")

            # ---------------- SUBPLOTS ----------------

            else:

                st.subheader("📊 Create Two Charts Together")

                col1, col2 = st.columns(2)

                with col1:
                    with st.expander(
                        "Chart 1 Settings",
                        expanded=True
                    ):
                        config1 = get_chart_config(
                            "subplot1",
                            "First Chart"
                        )

                with col2:
                    with st.expander(
                        "Chart 2 Settings",
                        expanded=True
                    ):
                        config2 = get_chart_config(
                            "subplot2",
                            "Second Chart"
                        )

                if st.button(
                    "🚀 Generate Subplots",
                    key="generate_subplots"
                ):

                    if config1 and config2:

                        try:
                            fig1 = draw_custom_chart(config1)
                            fig2 = draw_custom_chart(config2)
                            chart1, chart2 = st.columns(2)
                            with chart1:
                                st.plotly_chart(fig1, use_container_width=True)
                            with chart2:
                                st.plotly_chart(fig2, use_container_width=True)
                            st.markdown("""
<div style="
    background: linear-gradient(135deg, #082F4C, #087E9B);
    border: 1px solid #48CAE4;
    border-left: 6px solid #00B4D8;
    border-radius: 12px;
    padding: 14px 18px;
    color: #E0F7FA;
    font-weight: 600;
    margin: 10px 0;
">
    ✅ Both charts generated successfully!
</div>
""", unsafe_allow_html=True)

                        except Exception as e:
                            st.error(f"Chart Error: {e}")


        # ---------------- DATA PREVIEW ----------------

        with preview_tab:

            st.header("📋 Data Preview")

            st.dataframe(
                df.head(20),
                use_container_width=True
            )

            st.write("Dataset Shape:", df.shape)

        # ---------------- DATA QUALITY ----------------

        with quality_tab:

            st.header("🔍 Data Quality Report")

            quality = pd.DataFrame({
                "Data Type": df.dtypes.astype(str),
                "Missing Values": df.isnull().sum(),
                "Unique Values": df.nunique(),
                "Missing %": (
                    df.isnull().mean() * 100
                ).round(2)
            })

            st.dataframe(
                quality,
                use_container_width=True
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Missing Values",
                int(df.isnull().sum().sum())
            )

            col2.metric(
                "Duplicate Rows",
                int(df.duplicated().sum())
            )

            col3.metric(
                "Total Columns",
                df.shape[1]
            )

        # ---------------- DATA CLEANING ----------------

        with cleaning_tab:

            st.header("🧹 Automatic Data Cleaning")

            missing_strategy = st.selectbox(
                "Choose Missing Value Strategy",
                [
                    "Fill with Median/Mode",
                    "Drop Rows with Missing Values",
                    "Keep Missing Values"
                ]
            )

            remove_duplicates = st.checkbox(
                "Remove duplicate rows",
                value=True
            )

            if st.button("Clean Dataset"):

                clean_df = df.copy()

                # Handle missing values
                if missing_strategy == "Fill with Median/Mode":

                    for col in clean_df.columns:

                        if clean_df[col].isnull().any():

                            if pd.api.types.is_numeric_dtype(
                                clean_df[col]
                            ):

                                median_value = clean_df[col].median()

                                if pd.notna(median_value):
                                    clean_df[col] = clean_df[col].fillna(
                                        median_value
                                    )

                            else:

                                mode_value = clean_df[col].mode()

                                if not mode_value.empty:
                                    clean_df[col] = clean_df[col].fillna(
                                        mode_value[0]
                                    )

                elif missing_strategy == "Drop Rows with Missing Values":
                    clean_df = clean_df.dropna()

                # Remove duplicates
                if remove_duplicates:
                    clean_df = clean_df.drop_duplicates()

                st.session_state["clean_df"] = clean_df

                st.markdown("""
<div style="
    background: linear-gradient(135deg, #082F4C, #087E9B);
    border: 1px solid #48CAE4;
    border-left: 6px solid #00B4D8;
    border-radius: 12px;
    padding: 14px 18px;
    color: #E0F7FA;
    font-weight: 600;
    margin: 10px 0;
">
    ✅ Data cleaning completed!
</div>
""", unsafe_allow_html=True)

            # Show cleaning results
            clean_df = st.session_state.get("clean_df")

            if clean_df is not None:

                st.subheader("Cleaning Results")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("Before Cleaning")
                    st.metric("Rows", df.shape[0])
                    st.metric(
                        "Missing Values",
                        int(df.isnull().sum().sum())
                    )
                    st.metric(
                        "Duplicates",
                        int(df.duplicated().sum())
                    )

                with col2:
                    st.write("After Cleaning")
                    st.metric("Rows", clean_df.shape[0])
                    st.metric(
                        "Missing Values",
                        int(clean_df.isnull().sum().sum())
                    )
                    st.metric(
                        "Duplicates",
                        int(clean_df.duplicated().sum())
                    )

                st.subheader("Cleaned Dataset")

                st.dataframe(
                    clean_df.head(20),
                    use_container_width=True
                )

                csv = clean_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    "⬇️ Download Cleaned Dataset",
                    data=csv,
                    file_name="cleaned_dataset.csv",
                    mime="text/csv"
                )

            else:
                st.info("Click Clean Dataset to start data cleaning.")

    except Exception as e:
        st.error(f"Error: {e}")

else:
    st.markdown("""
<div style="
    background: linear-gradient(135deg, #082F4C, #087E9B);
    border: 1px solid #48CAE4;
    border-left: 6px solid #00B4D8;
    border-radius: 12px;
    padding: 14px 18px;
    color: #E0F7FA;
    font-weight: 600;
    margin: 10px 0;
">
    📂 Please upload a dataset to begin.
</div>
""", unsafe_allow_html=True)


