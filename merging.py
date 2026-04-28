import pandas as pd

df_coustomer = pd.DataFrame({
    "Coustomer_id": [1,2,3],
    "Name": ["Amit","Ved","Prateek"],
})

df_order = pd.DataFrame({
    "Coustomer_id": [1,2,4],
    "OrderAmount": [500,600,700]
})

df_merged = pd.merge(df_coustomer , df_order , on=("Coustomer_id") , how="right")
print(df_merged)