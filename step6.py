import polars as pl
import duckdb
import time

# === サンプルデータ（Parquet経由で共有） ===
# step3 で作った sample.parquet をそのまま使う

# =============================================
# 比較1: Parquet読み込み + フィルタ + 集計
# =============================================
print("=" * 60)
print("比較1: Parquetからフィルタ + 集計")
print("=" * 60)

# DuckDB（SQL）
result_duck = duckdb.sql("""
    SELECT
        department,
        AVG(salary) AS avg_salary,
        MAX(salary) AS max_salary,
        COUNT(*) AS headcount
    FROM 'sample.parquet'
    WHERE salary >= 400000
    GROUP BY department
    ORDER BY avg_salary DESC
""")
print("\n[DuckDB SQL]")
print(result_duck)

# Polars（DataFrame API）
result_pl = (
    pl.scan_parquet("sample.parquet")
    .filter(pl.col("salary") >= 400000)
    .group_by("department")
    .agg(
        pl.col("salary").mean().alias("avg_salary"),
        pl.col("salary").max().alias("max_salary"),
        pl.len().alias("headcount"),
    )
    .sort("avg_salary", descending=True)
    .collect()
)
print("\n[Polars LazyFrame]")
print(result_pl)

# =============================================
# 比較2: DuckDB から Polars DataFrameを直接クエリ
# =============================================
print("\n" + "=" * 60)
print("比較2: DuckDB → Polars DataFrame を直接クエリ")
print("=" * 60)

df_pl = pl.read_parquet("sample.parquet")

# DuckDB は Polars DataFrame を直接SQLで操作できる
result = duckdb.sql("""
    SELECT department, AVG(salary) AS avg_salary
    FROM df_pl
    WHERE age >= 30
    GROUP BY department
    ORDER BY avg_salary DESC
""")
print("\n[DuckDB querying Polars DataFrame]")
print(result)

# =============================================
# 比較3: DuckDB の結果を Polars DataFrame に変換
# =============================================
print("\n" + "=" * 60)
print("比較3: DuckDB → Polars 変換")
print("=" * 60)

result_as_pl = duckdb.sql("""
    SELECT department, COUNT(*) AS cnt
    FROM 'sample.parquet'
    GROUP BY department
    ORDER BY cnt DESC
""").pl()

print(f"\n型: {type(result_as_pl)}")
print(result_as_pl)

# =============================================
# 比較4: Polars SQL（Polars自身のSQL機能）
# =============================================
print("\n" + "=" * 60)
print("比較4: Polars SQLコンテキスト")
print("=" * 60)

df = pl.read_parquet("sample.parquet")
result_sql = pl.sql("""
    SELECT
        department,
        AVG(salary) AS avg_salary,
        COUNT(*) AS headcount
    FROM df
    WHERE salary >= 500000
    GROUP BY department
    ORDER BY avg_salary DESC
""")
print(f"\n型: {type(result_sql)}")
print(result_sql.collect() if isinstance(result_sql, pl.LazyFrame) else result_sql)

# =============================================
# 使い分けまとめ
# =============================================
print("\n" + "=" * 60)
print("使い分けの観点")
print("=" * 60)
print("""
| 観点             | Polars             | DuckDB              |
|------------------|--------------------|--------------------|
| インターフェース   | DataFrame API      | SQL                |
| 得意な場面        | ETLパイプライン     | アドホック分析       |
| 遅延評価          | LazyFrame          | 常に遅延            |
| ファイル直接クエリ  | scan_parquet等     | FROM 'file.parquet' |
| 相互運用          | .to_pandas()等     | .pl() で変換可能    |
| 依存関係          | ゼロ               | ゼロ                |
""")