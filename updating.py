import pandas as pd 
data = {
    "Name": ["Amit","Raj","Prateek","Shivam","Rahul","Ved","Sanjay","Pavan"],
    "Age": [18,25,32,36,24,26,28,35],
    "Salary": [45000,36000,60000,50000,40000,70000,80000,55000],
    "Performence_score": [58,85,69,87,86,89,96,69]
    
}

df = pd.DataFrame(data)
print(df)
df.drop([1,3,4] , inplace=True)
print(df)
df.drop(columns="Name" , inplace=True)
print(df)