class ReportGenerator:

    @staticmethod
    def generate_report(result):

        report = []

        report.append("AI BUSINESS INTELLIGENCE REPORT")
        report.append("=" * 50)

        report.append(f"Rows: {result['rows']}")
        report.append(f"Columns: {result['columns']}")
        report.append(f"Duplicates: {result['duplicates']}")

        report.append("\nMissing Values")

        for col, value in result["missing_values"].items():
            report.append(f"{col}: {value}")

        report.append("\nStatistics")

        for col, stats in result["statistics"].items():

            report.append(f"\n{col}")

            for key, value in stats.items():
                report.append(f"{key}: {value}")

        return "\n".join(report)