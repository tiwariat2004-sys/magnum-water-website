import pandas as pd 

df_region1 = pd.DataFrame({
    "Customer_id": [1,2],
    "Name": ["Amit", "Rahul"]
})

df_Region2 = pd.DataFrame({
    "Customer_id": [3,4],
    "Name": ["Ved", "Prateek"]
})

df_concat = pd.concat([df_region1 , df_Region2] , axis=0 , ignore_index=True)
print(df_concat)