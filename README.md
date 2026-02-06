# polars-intro

Polars の入門検証リポジトリです。基本操作から遅延評価の最適化、pandas・DuckDB との使い分けまでをステップバイステップで検証しました。

📝 **Zenn 記事**: [Polars入門 ── 基本操作からpandas・DuckDBとの使い分けまで検証した](https://zenn.dev/toshiro3/articles/polars-intro-with-pandas-duckdb-comparison)

## 検証環境

| 項目 | バージョン |
|------|-----------|
| Python | 3.14.2 |
| Polars | 1.38.0 |
| pandas | 3.0.0 |
| DuckDB | 1.4.4 |
| PyArrow | 23.0.0 |
| uv | 最新 |

## セットアップ

```bash
# uv のインストール（未導入の場合）
curl -LsSf https://astral.sh/uv/install.sh | sh

# 依存関係のインストール
uv sync
```

## 各ステップの概要

| ファイル | テーマ |
|---------|--------|
| `step1.py` | 環境構築の確認、DataFrameの作成と基本表示 |
| `step2.py` | select / filter / sort / group_by / メソッドチェーン |
| `step3.py` | CSV / Parquet の読み書き、scan（遅延読み込み）、ファイルサイズ比較 |
| `step4.py` | 遅延評価（Lazy API）、`explain()` によるクエリプラン確認 |
| `step5.py` | pandas との書き方・挙動比較（NULL の扱いなど） |
| `step6.py` | DuckDB との相互運用と使い分け |

## 実行方法

各ステップを順に実行してください。step3 以降は前のステップで生成されるファイルに依存するものがあります。

```bash
uv run python step1.py
uv run python step2.py
uv run python step3.py  # sample.csv, sample.parquet を生成
uv run python step4.py  # step3 で生成した parquet を使用
uv run python step5.py
uv run python step6.py  # step3 で生成した parquet を使用
```
