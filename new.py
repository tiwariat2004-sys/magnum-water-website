import pandas as pd 


df = pd.read_csv("sales_data_sample.csv" , encoding="latin1")
df.drop(columns= "SALES" , inplace=True)
print(df)
#print(df.isnull())
df.loc[1,"STATE"] = "Rewa"
df.loc[2,"STATE"] = "Satna"
print(df.isnull())
df.to_csv("file.csv")