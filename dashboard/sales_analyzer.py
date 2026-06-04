import pandas as pd
import numpy as np


class SalesAnalyzer:

    def __init__(self):
        self.__data = None

    def load_data(self, uploaded_file):

        if uploaded_file.name.endswith(".csv"):
            self.__data = pd.read_csv(uploaded_file)

        elif uploaded_file.name.endswith(".xlsx"):
            self.__data = pd.read_excel(uploaded_file)

        return self.__data

    def get_data(self):
        return self.__data

    def analyze(self):

        df = self.__data

        return {
            "rows": df.shape[0],
            "columns": df.shape[1],
            "duplicates": int(df.duplicated().sum()),
            "missing_values": df.isnull().sum().to_dict(),
            "statistics": df.describe().to_dict()
        }

    def remove_duplicates(self):
        return self.__data.drop_duplicates()

    def fill_missing_values(self):

        df = self.__data

        for col in df.select_dtypes(include=["int64", "float64"]).columns:
            df[col] = df[col].fillna(df[col].mean())

        return df

    def detect_outliers(self, column):

        df = self.__data

        q1 = df[column].quantile(0.25)
        q3 = df[column].quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        return df[
            (df[column] < lower)
            |
            (df[column] > upper)
        ]