import kagglehub
import pandas as pd
import os

# descargar dataset
path = kagglehub.dataset_download("binovi/wholesale-customers-data-set")

print("Path:", path)

# archivo dentro del dataset
file = os.path.join(path, "Wholesale customers data.csv")

# cargar dataset
df = pd.read_csv(file)

print(df.head())
print(df.shape)