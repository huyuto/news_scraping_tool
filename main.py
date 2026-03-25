import os
import requests
import pandas as pd
from bs4 import BeautifulSoup


URL = "https://news.ycombinator.com/"
OUTPUT_FILE = "output/news.csv"


def fetch_html(url: str) -> str:
    """WebページのHTMLを取得する"""
    res = requests.get(url)

    if res.status_code != 200:
        raise Exception(f"ページ取得失敗: {res.status_code}")

    return res.text


def parse_news(html: str) -> list[dict]:
    """ニュース情報を取得する"""
    soup = BeautifulSoup(html, "html.parser")

    titles = soup.find_all("span", class_="titleline")

    news_list = []

    for title in titles:
        a_tag = title.find("a")

        if not a_tag:
            continue

        news_list.append({
            "タイトル": a_tag.text,
            "リンク": a_tag.get("href")
        })

    return news_list


def save_csv(news_list: list[dict], output_path: str) -> None:
    """CSVとして保存"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    df = pd.DataFrame(news_list)
    df.to_csv(output_path, index=False, encoding="utf-8-sig")


def main() -> None:
    try:
        html = fetch_html(URL)
        news_list = parse_news(html)
        save_csv(news_list, OUTPUT_FILE)

        print("スクレイピングが完了しました。")
        print(f"出力ファイル: {OUTPUT_FILE}")

    except Exception as e:
        print(f"エラーが発生しました: {e}")


if __name__ == "__main__":
    main()
    