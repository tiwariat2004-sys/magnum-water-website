import pandas as pk


data = {
    "Name": ["Amit", "Ved" , "prateek" , "Bobby"],
    "Age": [25,32,26,35],
    "Salary": [10000,20012,44510,54201]
}

df = pk.DataFrame(data)

df.sort_values(by=["Name" , "Age"] ,ascending=True , inplace=True)
print(df)

avg_salary = df["Salary"].min()
print("Average Salary is : " , avg_salary)