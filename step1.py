import polars as pl

# バージョン確認
print(f"Polars version: {pl.__version__}")
print()

# DataFrameの作成
df = pl.DataFrame({
    "name": ["Alice", "Bob", "Charlie", "Diana"],
    "age": [28, 35, 42, 31],
    "department": ["Engineering", "Sales", "Engineering", "Sales"],
    "salary": [600000, 450000, 750000, 500000],
})

print("=== DataFrame ===")
print(df)
print()

print("=== dtypes ===")
print(df.dtypes)
print()

print("=== schema ===")
print(df.schema)
print()

print("=== shape ===")
print(df.shape)