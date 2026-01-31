import requests
import time as t


class GoldCrawler:
    def __init__(self):
        self.url = "https://BrsApi.ir/Api/Market/Gold_Currency.php?key=BHq2Vfw7r9uXkTXJXjKmuIqrVLE7zriu"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 OPR/106.0.0.0",
            "Accept": "application/json, text/plain, */*",
        }
        self.data = None
        self.max_retries = 5

    def fetch(self):
        attempts = 0
        for attempt in range(1, self.max_retries + 1):
            try:
                response = requests.get(self.url, headers=self.headers)
                response.raise_for_status()

                json_data = response.json()
                gold_list = json_data.get("gold")

                if not gold_list:
                    raise ValueError("No gold data found")

                self.data = gold_list[0]
                return self.data

            except (requests.exceptions.RequestException, ValueError) as e:
                attempts += 1
                print(f"attempt: ({attempts} / {self.max_retries}): {e} ")
                t.sleep(10)

        raise RuntimeError("Failed to fetch gold price after multiple attempts")

    def get_data(self):
        if self.data is None:
            self.fetch()
        return self.data


class GoldServise:
    def __init__(self):
        self.crawling = GoldCrawler()

    def get_information(self):
        data = self.crawling.get_data()

        price = "{:,}".format(data["price"])
        time = data["time"]
        date = data["date"]
        return {"date": date, "time": time, "price": price}
