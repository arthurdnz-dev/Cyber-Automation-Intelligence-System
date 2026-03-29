import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

def collect_data(url: str) -> dict:
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code != 200:
            return {
                "url": url,
                "status": "fail",
                "error": f"HTTP {response.status_code}"
            }

        soup = BeautifulSoup(response.text, "html.parser")

        titles = [h2.get_text(strip=True) for h2 in soup.find_all("h2")]

        return {
            "url": url,
            "status": "success",
            "titles": titles,
            "total_titles": len(titles)
        }

    except requests.exceptions.Timeout:
        return {
            "url": url,
            "status": "fail",
            "error": "Timeout na requisição"
        }

    except requests.exceptions.RequestException as e:
        return {
            "url": url,
            "status": "fail",
            "error": str(e)
        }