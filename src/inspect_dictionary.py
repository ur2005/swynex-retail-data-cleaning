
import pandas as pd

file_path = "data/data-dictionary.xlsx"

df = pd.read_excel(file_path)

print("DATA DICTIONARY")
print("----------------")
print(df.to_string(index=False))
