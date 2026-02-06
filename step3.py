import polars as pl

# === 1. サンプルデータ生成 & CSV書き出し ===
df = pl.DataFrame({
    "user_id": range(1, 10001),
    "name": [f"user_{i:05d}" for i in range(1, 10001)],
    "age": [20 + (i % 50) for i in range(10000)],
    "department": [["Engineering", "Sales", "Marketing", "HR", "Finance"][i % 5]
                   for i in range(10000)],
    "salary": [300000 + (i * 100 % 500000) for i in range(10000)],
})

# CSV書き出し
df.write_csv("sample.csv")
print("CSV written: sample.csv")

# Parquet書き出し
df.write_parquet("sample.parquet")
print("Parquet written: sample.parquet")
print()

# === 2. CSVの読み込み ===
df_csv = pl.read_csv("sample.csv")
print("=== read_csv ===")
print(df_csv.head())
print(f"shape: {df_csv.shape}")
print(f"schema: {df_csv.schema}")
print()

# === 3. Parquetの読み込み ===
df_pq = pl.read_parquet("sample.parquet")
print("=== read_parquet ===")
print(df_pq.head())
print(f"shape: {df_pq.shape}")
print(f"schema: {df_pq.schema}")
print()

# === 4. scan（遅延読み込み）との違い ===
# read = 即座にメモリに全件読み込み
# scan = LazyFrameを返す（実際の読み込みは collect() まで遅延）
lf_csv = pl.scan_csv("sample.csv")
lf_pq = pl.scan_parquet("sample.parquet")

print("=== scan_csv の型 ===")
print(f"type: {type(lf_csv)}")
print(f"schema: {lf_csv.collect_schema()}")
print()

print("=== scan_parquet の型 ===")
print(f"type: {type(lf_pq)}")
print(f"schema: {lf_pq.collect_schema()}")
print()

# === 5. scan → フィルタ → collect（遅延評価の流れ）===
result = (
    pl.scan_parquet("sample.parquet")
    .filter(pl.col("department") == "Engineering")
    .filter(pl.col("salary") >= 500000)
    .select("user_id", "name", "salary")
    .sort("salary", descending=True)
    .head(5)
    .collect()
)
print("=== scan → filter → collect ===")
print(result)
print()

# === 6. ファイルサイズの比較 ===
import os
csv_size = os.path.getsize("sample.csv")
pq_size = os.path.getsize("sample.parquet")
print(f"CSV size:     {csv_size:>10,} bytes")
print(f"Parquet size: {pq_size:>10,} bytes")
print(f"Compression ratio: {csv_size / pq_size:.1f}x")