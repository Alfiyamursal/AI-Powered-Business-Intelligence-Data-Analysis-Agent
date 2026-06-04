from abc import ABC, abstractmethod
import pandas as pd


class Analyzer(ABC):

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

    @abstractmethod
    def analyze(self):
        pass