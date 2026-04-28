import pandas as pd 

data = {
    "Name": ["Amit","Raj","Prateek","Shivam","Rahul","Ved","Sanjay","Pavan"],
    "Age": [18,25,32,36,24,26,28,35],
    "Salary": [45000,36000,60000,50000,40000,70000,80000,55000],
    "Performence_score": [58,85,69,87,86,89,96,69]
    
}

df = pd.DataFrame(data)
filtered = df[df["Salary"] >= 50000]
print(filtered)

print("Employe list age >30 + slary >50000")
filtered_row = df[(df["Age"] >= 30) & (df["Salary"] >= 50000)]
print(filtered_row)
filtered_or = df[(df["Age"] > 30) | (df["Performence_score"] > 90)]
print("employe where age is 30> and Performence_score > 90")
print(filtered_or)
