import pandas as pd
import random
from faker import Faker

fake = Faker("en_IN")

ROWS = 60

degrees = ["B.Tech", "B.Sc", "MBA", "B.Com", "M.Tech"]
states = ["GJ", "MH", "KA", "TN", "RJ", "DL", "WB", "PB", "HR", "TS"]
email_domains = ["gmail.com", "outlook.com", "yahoo.com", "college.edu"]

data = {
    "ID": [],
    "Full_Name": [],
    "Email": [],
    "Degree": [],
    "Grad_Year": [],
    "Phone": [],
    "Permanent_Address": [],
    "Present_Address": [],
}

for i in range(1, ROWS + 1):
    name = fake.name()
    username = name.lower().replace(" ", ".")
    email = f"{username}{random.randint(10,99)}@{random.choice(email_domains)}"

    data["ID"].append(f"AL{str(i).zfill(3)}")
    data["Full_Name"].append(name)
    data["Email"].append(email)
    data["Degree"].append(random.choice(degrees))
    data["Grad_Year"].append(random.randint(2014, 2024))
    data["Phone"].append(f"+91 {random.randint(7000000000, 9999999999)}")
    data["Permanent_Address"].append(
        f"{fake.street_name()}, {fake.city()}, {random.choice(states)}"
    )
    data["Present_Address"].append(
        f"{fake.street_name()}, {fake.city()}, {random.choice(states)}"
    )

df = pd.DataFrame(data)
df.to_excel("student.xlsx", index=False)

print("Excel generated with email field & fresh data! ")