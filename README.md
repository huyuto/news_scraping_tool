# News Scraping Tool

ニュースサイトから記事情報を自動で取得するPythonツールです。

## 概要

このツールは、Webページ上のニュース記事の取得を自動化するためのものです。  
記事のタイトルとリンクを抽出し、CSVファイルとして出力します。

## できること

- Webページからニュース記事を取得
- タイトルとリンクを抽出
- 取得したデータをCSV形式で保存
- 出力結果を output フォルダに保存

## 使用技術

- Python
- requests
- BeautifulSoup
- pandas

## 実行方法

python main.py

## 入力データ

対象URL：
https://news.ycombinator.com/

## 出力データ例

タイトル,リンク
Example News Title 1,https://example.com/1
Example News Title 2,https://example.com/2

※ サイト構造の変更により取得できない場合があります。