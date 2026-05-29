import pandas as pd

csv_file = "students.csv"

excel_file = "students.xlsx"

df = pd.read_csv(csv_file, dtype={"phone": str})
df.to_excel(excel_file, index=False)

print("Converted csv to excel...")