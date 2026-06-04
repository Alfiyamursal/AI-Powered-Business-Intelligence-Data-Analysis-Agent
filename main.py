from utils.api_service import APIService


def main():

    print(
        "AI-Powered Business Intelligence Agent"
    )

    print(
        "\nGetting Currency Exchange Data..."
    )

    data = APIService.get_exchange_rates()

    print(data)


if __name__ == "__main__":
    main()