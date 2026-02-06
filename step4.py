import polars as pl
import time

# === 1. Eager vs Lazy の書き方比較 ===

# Eager（即時評価）
df = pl.read_parquet("sample.parquet")
result_eager = (
    df
    .filter(pl.col("department") == "Engineering")
    .select("user_id", "name", "salary")
    .sort("salary", descending=True)
    .head(5)
)
print("=== Eager result ===")
print(result_eager)
print()

# Lazy（遅延評価）
result_lazy = (
    pl.scan_parquet("sample.parquet")
    .filter(pl.col("department") == "Engineering")
    .select("user_id", "name", "salary")
    .sort("salary", descending=True)
    .head(5)
    .collect()
)
print("=== Lazy result ===")
print(result_lazy)
print()

# === 2. クエリプランの確認 ===
# 遅延評価では collect() する前にクエリプランを確認できる
lazy_query = (
    pl.scan_parquet("sample.parquet")
    .filter(pl.col("department") == "Engineering")
    .filter(pl.col("salary") >= 500000)
    .select("user_id", "name", "salary")
    .sort("salary", descending=True)
    .head(5)
)

# 論理プラン（ユーザーが書いた通りの操作順序）
print("=== 論理プラン ===")
print(lazy_query.explain(optimized=False))
print()

# 最適化後のプラン（Polarsが最適化した実行順序）
print("=== 最適化済みプラン ===")
print(lazy_query.explain(optimized=True))
print()

# 結果の取得
print("=== 実行結果 ===")
print(lazy_query.collect())
print()

# === 3. DataFrame → LazyFrame の変換 ===
# read_csv で読み込んだ後でも .lazy() で LazyFrame に変換できる
df = pl.read_csv("sample.csv")
result = (
    df.lazy()
    .filter(pl.col("department").is_in(["Engineering", "Marketing"]))
    .group_by("department")
    .agg(
        pl.col("salary").mean().alias("avg_salary"),
        pl.col("salary").median().alias("median_salary"),
        pl.len().alias("count"),
    )
    .sort("avg_salary", descending=True)
    .collect()
)
print("=== DataFrame → lazy() → collect() ===")
print(result)
print()

# === 4. explain で group_by の最適化も確認 ===
lazy_agg = (
    pl.scan_parquet("sample.parquet")
    .filter(pl.col("salary") >= 400000)
    .group_by("department")
    .agg(
        pl.col("salary").mean().alias("avg_salary"),
        pl.col("name").count().alias("count"),
    )
    .sort("avg_salary", descending=True)
)

print("=== group_by のクエリプラン ===")
print(lazy_agg.explain())
print()

print("=== group_by の実行結果 ===")
print(lazy_agg.collect())