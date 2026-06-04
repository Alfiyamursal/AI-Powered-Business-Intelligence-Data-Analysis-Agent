import streamlit as st
import pandas as pd
import sys
import os


from dashboard.report_generator import ReportGenerator

# Fix Import Path
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from dashboard.sales_analyzer import SalesAnalyzer
from dashboard.report_generator import ReportGenerator
from dashboard.file_manager import FileManager


st.set_page_config(
    page_title="AI Business Intelligence Agent",
    layout="wide"
)

st.title("📊 AI-Powered Business Intelligence & Data Analyst Agent")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    analyzer = SalesAnalyzer()

    df = analyzer.load_data(uploaded_file)

    st.success("Dataset Uploaded Successfully")

    # Preview
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # Dataset Information
    st.subheader("Dataset Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Rows", df.shape[0])

    with col2:
        st.metric("Columns", df.shape[1])

    # Missing Values
    st.subheader("Missing Values")
    st.dataframe(df.isnull().sum())

    # Duplicates
    st.subheader("Duplicate Records")

    duplicates = df.duplicated().sum()

    st.write(
        f"Duplicate Rows Found: {duplicates}"
    )

    # Statistics
    st.subheader("Statistical Summary")

    st.dataframe(
        df.describe(include="all")
    )

    # Remove Duplicates
    if st.button("Remove Duplicates"):

        df = analyzer.remove_duplicates()

        st.success(
            "Duplicates Removed Successfully"
        )

        st.dataframe(df.head())

    # Fill Missing Values
    if st.button("Fill Missing Values"):

        df = analyzer.fill_missing_values()

        st.success(
            "Missing Values Filled"
        )

        st.dataframe(df.head())

    # Outlier Detection
    numeric_cols = df.select_dtypes(
        include=["int64", "float64"]
    ).columns

    if len(numeric_cols) > 0:

        st.subheader("Outlier Detection")

        selected_col = st.selectbox(
            "Select Numeric Column",
            numeric_cols
        )

        outliers = analyzer.detect_outliers(
            selected_col
        )

        st.write(
            f"Outliers Found: {len(outliers)}"
        )

        st.dataframe(outliers)

    # Charts
    st.subheader("Charts")

    selected_chart_col = st.selectbox(
        "Select Column For Chart",
        df.columns
    )

    chart_data = (
        df[selected_chart_col]
        .value_counts()
        .head(20)
    )

    st.bar_chart(chart_data)

    # AI Insights
    st.subheader("AI Insights")

    st.write(
        f"Total Records: {df.shape[0]}"
    )

    st.write(
        f"Total Columns: {df.shape[1]}"
    )

    if len(numeric_cols) > 0:

        for col in numeric_cols:

            st.write(
                f"Average {col}: "
                f"{round(df[col].mean(),2)}"
            )

    # Report
    result = analyzer.analyze()

    report = ReportGenerator.generate_report(
        result
    )

    FileManager.save_report(report)

    st.subheader("Generated Report")

    st.text(report)

    # Download CSV
    csv = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Cleaned Dataset",
        data=csv,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )

else:

    st.info(
        "Please upload a CSV or Excel file."
    )