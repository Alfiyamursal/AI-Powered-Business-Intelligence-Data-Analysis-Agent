import requests


class APIService:

    @staticmethod
    def get_exchange_rates():

        url = "https://open.er-api.com/v6/latest/USD"

        try:

            response = requests.get(url)

            return response.json()

        except Exception as e:

            return {
                "error": str(e)
            }