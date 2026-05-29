import pandas as pd

excel_file = "students.xlsx"

csv_file = "students.csv"

df = pd.read_excel(excel_file, dtype={"phone": str})
df.to_csv(csv_file, index=False)

print("Converted excel to csv...")