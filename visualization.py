import matplotlib.pyplot as plt


class Visualizer:

    @staticmethod
    def histogram(df, column):

        plt.figure(figsize=(8, 5))

        df[column].hist()

        plt.title(column)

        plt.savefig(
            f"reports/{column}.png"
        )

        plt.close()

    @staticmethod
    def bar_chart(df, column):

        plt.figure(figsize=(8, 5))

        df[column].value_counts().plot(
            kind="bar"
        )

        plt.title(column)

        plt.savefig(
            f"reports/{column}_bar.png"
        )

        plt.close()