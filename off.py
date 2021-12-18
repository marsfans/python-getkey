import pandas as pd

df1 = pd.DataFrame({'Data': [11, 13, 12, 19]})
df2 = pd.DataFrame({'Data': [21, 23, 67, 34]})
df3 = pd.DataFrame({'Data': [23, 45, 11, 78]})

writer = pd.ExcelWriter('pd.xlsx', engine='xlsxwriter')

df1.to_excel(writer, sheet_name='sheet1')
df2.to_excel(writer, sheet_name='sheet1',startcol=4)
df3.to_excel(writer, sheet_name='sheet1',startcol=8)
writer.save()
