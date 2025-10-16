import pandas as pd
import time

# Step 1: Create in-memory dataset
data = {
    "id": range(1, 100001),  # 100k rows
    "name": [f"Employee{i}" for i in range(1, 100001)],
    "salary": [3000 + i * 10 for i in range(1, 100001)]
}

# In-memory DataFrame
df_memory = pd.DataFrame(data)

# --- Disk-based processing ---
# Save CSV to disk
csv_path = "employees.csv"
df_memory.to_csv(csv_path, index=False)

start_disk = time.time()
df_disk = pd.read_csv(csv_path)
df_disk_filtered = df_disk[df_disk["salary"] > 500000]
end_disk = time.time()
print(f"Disk-based processing time: {end_disk - start_disk:.2f} seconds")

# --- In-memory processing ---
start_memory = time.time()
df_memory_filtered = df_memory[df_memory["salary"] > 500000]
end_memory = time.time()
print(f"In-memory processing time: {end_memory - start_memory:.2f} seconds")

# Optional: show first few rows
print("Filtered in-memory data:")
print(df_memory_filtered.head())
