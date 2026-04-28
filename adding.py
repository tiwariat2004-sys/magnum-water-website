import pandas as dk


data = {
    "Name": ["Amit","None","Prateek","Shivam","Rahul","Ved","Sanjay","Pavan"],
    "Age": [18,None,32,36,24,26,28,35],
    "Salary": [45000,None,60000,50000,40000,70000,80000,55000],
    "Performence_score": [58,None,69,87,86,89,96,69]
    
}

df = dk.DataFrame(data)
print(df)



 
