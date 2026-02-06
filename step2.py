import polars as pl

df = pl.DataFrame({
    "name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "age": [28, 35, 42, 31, 26],
    "department": ["Engineering", "Sales", "Engineering", "Sales", "Engineering"],
    "salary": [600000, 450000, 750000, 500000, 550000],
})

# 1. 列の選択（select）
print("=== select: 列を選ぶ ===")
print(df.select("name", "age"))
print()

# 2. Expressionを使った列選択
print("=== select: Expressionで加工しながら選択 ===")
print(df.select(
    pl.col("name"),
    pl.col("salary") / 10000,                        # そのまま演算（列名はsalaryのまま）
    (pl.col("salary") / 10000).alias("salary_man"),   # aliasで列名を変更
))
print()

# 3. フィルタ（filter）
print("=== filter: 複数条件 ===")
print(df.filter(
    (pl.col("department") == "Engineering") & (pl.col("age") >= 30)
))
print()

# 4. ソート（sort）
print("=== sort: 複数キーでソート ===")
print(df.sort("department", "salary", descending=[False, True]))
print()

# 5. 列の追加（with_columns）
print("=== with_columns: 列を追加・変換 ===")
print(df.with_columns(
    (pl.col("salary") * 12).alias("annual_salary"),
    (pl.col("age") >= 30).alias("is_senior"),
))
print()

# 6. group_by + agg（集計）
print("=== group_by: 部門ごとの集計 ===")
print(df.group_by("department").agg(
    pl.col("salary").mean().alias("avg_salary"),
    pl.col("salary").max().alias("max_salary"),
    pl.len().alias("headcount"),
))
print()

# 7. pandasとの比較: メソッドチェーン
print("=== メソッドチェーンで一連の操作 ===")
result = (
    df
    .filter(pl.col("department") == "Engineering")
    .with_columns(
        (pl.col("salary") * 1.1).cast(pl.Int64).alias("salary_after_raise")
    )
    .select("name", "salary", "salary_after_raise")
    .sort("salary_after_raise", descending=True)
)
print(result)