import pandas as pk


data = {
    "Name": ["Amit", "Ved" , "prateek" , "Bobby" , "Shivam" , "Rahul"],
    "Age": [25,35,24,35,35,24],
    "Salary": [50000,60000,54000,74000,48000,52000]
}

df = pk.DataFrame(data)

group = df.groupby(["Age" , "Name"])["Salary"].sum()
print(group)
