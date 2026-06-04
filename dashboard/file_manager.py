class FileManager:

    @staticmethod
    def save_report(report):

        with open(
            "report.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(report)