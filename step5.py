import polars as pl
import pandas as pd
import time

# === 同じデータを両方で用意 ===
data = {
    "user_id": list(range(1, 10001)),
    "name": [f"user_{i:05d}" for i in range(1, 10001)],
    "age": [20 + (i % 50) for i in range(10000)],
    "department": [["Engineering", "Sales", "Marketing", "HR", "Finance"][i % 5]
                   for i in range(10000)],
    "salary": [300000 + (i * 100 % 500000) for i in range(10000)],
}

df_pd = pd.DataFrame(data)
df_pl = pl.DataFrame(data)

# =============================================
# 比較1: 列選択 + フィルタ + ソート
# =============================================
print("=" * 60)
print("比較1: フィルタ → 列選択 → ソート → Top5")
print("=" * 60)

# pandas
result_pd = (
    df_pd[df_pd["department"] == "Engineering"]
    [["user_id", "name", "salary"]]
    .sort_values("salary", ascending=False)
    .head(5)
)
print("\n[pandas]")
print(result_pd.to_string(index=False))

# Polars
result_pl = (
    df_pl
    .filter(pl.col("department") == "Engineering")
    .select("user_id", "name", "salary")
    .sort("salary", descending=True)
    .head(5)
)
print("\n[Polars]")
print(result_pl)

# =============================================
# 比較2: group_by + 集計
# =============================================
print("\n" + "=" * 60)
print("比較2: group_by 集計")
print("=" * 60)

# pandas
result_pd = (
    df_pd
    .groupby("department")
    .agg(
        avg_salary=("salary", "mean"),
        max_salary=("salary", "max"),
        headcount=("user_id", "count"),
    )
    .sort_values("avg_salary", ascending=False)
    .reset_index()
)
print("\n[pandas]")
print(result_pd.to_string(index=False))

# Polars
result_pl = (
    df_pl
    .group_by("department")
    .agg(
        pl.col("salary").mean().alias("avg_salary"),
        pl.col("salary").max().alias("max_salary"),
        pl.col("user_id").count().alias("headcount"),
    )
    .sort("avg_salary", descending=True)
)
print("\n[Polars]")
print(result_pl)

# =============================================
# 比較3: 列の追加・変換
# =============================================
print("\n" + "=" * 60)
print("比較3: 列の追加")
print("=" * 60)

# pandas
df_pd2 = df_pd.copy()
df_pd2["annual_salary"] = df_pd2["salary"] * 12
df_pd2["salary_rank"] = df_pd2["salary"].rank(ascending=False, method="min").astype(int)
print("\n[pandas]")
print(df_pd2[["name", "salary", "annual_salary", "salary_rank"]].head().to_string(index=False))

# Polars
result_pl = (
    df_pl
    .with_columns(
        (pl.col("salary") * 12).alias("annual_salary"),
        pl.col("salary").rank(descending=True, method="min").alias("salary_rank"),
    )
    .select("name", "salary", "annual_salary", "salary_rank")
    .head(5)
)
print("\n[Polars]")
print(result_pl)

# =============================================
# 比較4: NULL（欠損値）の扱い
# =============================================
print("\n" + "=" * 60)
print("比較4: NULLの扱い")
print("=" * 60)

# pandas（NaNを使う）
df_null_pd = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "score": [90.0, None, 85.0],
})
print("\n[pandas]")
print(df_null_pd)
print(f"dtypes:\n{df_null_pd.dtypes}")

# Polars（nullを使う）
df_null_pl = pl.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "score": [90, None, 85],
})
print("\n[Polars]")
print(df_null_pl)
print(f"schema: {df_null_pl.schema}")

# null判定
print("\n[Polars] null判定:")
print(df_null_pl.with_columns(
    pl.col("score").is_null().alias("is_null"),
    pl.col("score").fill_null(0).alias("score_filled"),
))