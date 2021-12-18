import pandas as pd

df = pd.DataFrame({'Data': [10, 20, 30, 20, 30, 15]})

writer = pd.ExcelWriter('pd_chart.xlsx', engine='xlsxwriter')
df.to_excel(writer, sheet_name='sheet1')
workbook = writer.book
worksheet = writer.sheets['sheet1']

chart = workbook.add_chart({'type': 'column'})
chart.add_series({'values': '=sheet1!$B$2:$B$6'})
chart1 = workbook.add_chart({'type': 'line'})
chart1.add_series({'values': '=sheet1!$B$2:$B$6'})
chart2 = workbook.add_chart({'type': 'pie'})
chart2.add_series({'values': '=sheet1!$B$2:$B$6'})

worksheet.insert_chart('D2', chart)
worksheet.insert_chart('L2', chart1)
worksheet.insert_chart('D18', chart2)
writer.save()
