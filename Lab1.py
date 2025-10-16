import pandas as pd
import os
import time

# Читання CSV
csv_file = "transactions_data.csv"   

start = time.time()
df_csv = pd.read_csv(csv_file)
print("Час читання CSV:", time.time() - start, "секунд")

print("\nДані з CSV:")
print(df_csv.head())

# Попередня обробка
df_csv["amount"] = df_csv["amount"].replace(r'[\$,]', '', regex=True).astype(float)

# Збереження у форматі Parquet
parquet_file = "transactions_data.parquet"
df_csv.to_parquet(parquet_file, engine="pyarrow", compression="snappy")
print("\nФайл збережено у форматі Parquet.")

start = time.time()
df_parquet = pd.read_parquet(parquet_file)
print("Час читання Parquet:", time.time() - start, "секунд")


# Порівняння розмірів файлів
csv_size = os.path.getsize(csv_file) / 1024 
parquet_size = os.path.getsize(parquet_file) / 1024

print(f"\nРозмір CSV: {csv_size:.2f} KB")
print(f"Розмір Parquet: {parquet_size:.2f} KB")

# ЗАПИТИ (порівняння продуктивності)

# Прості запити 
print("\n\nПрості запити:")

start = time.time()
print("\nCSV – середня сума:", df_csv["amount"].mean())
print("CSV – максимальна:", df_csv["amount"].max())
print("CSV – мінімальна:", df_csv["amount"].min())
print("Час для CSV:", time.time() - start, "секунд")

start = time.time()
print("\nParquet – середня сума:", df_parquet["amount"].mean())
print("Parquet – максимальна:", df_parquet["amount"].max())
print("Parquet – мінімальна:", df_parquet["amount"].min())
print("Час для Parquet:", time.time() - start, "секунд")


# Групові запити (середня сума транзакцій по штатах)
print("\n\nГрупові запити:")

start = time.time()
print("\nCSV – середня сума по штатах:")
print(df_csv.groupby("merchant_state")["amount"].mean().head(10))  # для прикладу тільки перші 10 штатів
print("Час для CSV:", time.time() - start, "секунд")

start = time.time()
print("\nParquet – середня сума по штатах:")
print(df_parquet.groupby("merchant_state")["amount"].mean().head(10))
print("Час для Parquet:", time.time() - start, "секунд")
