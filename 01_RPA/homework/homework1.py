from openpyxl import load_workbook
wb=load_workbook('./homework/scores.xlsx')
sheet=wb.active

sheet['H1'] = '총점'
sheet['I1'] = '성적'

for n in range(2,sheet.max_row+1):
    score= 10
    sheet.cell(row=n, column=4, value=score)

    sheet.cell(row=n, column=8, value= f'=SUM(B{n}:G{n})')

    total= 0
    for col in range(2, 8):
        total = total + sheet.cell(row=n, column=col).value

    attendance = sheet.cell(row=n, column=2).value

    if attendance < 5:
        grades = 'F'
    elif total >= 90:
        grades = 'A'
    elif total >= 80:
        grades = 'B'
    elif total >= 70:
        grades = 'C'
    else:
        grades = 'D'
        
    sheet.cell(row=n, column=9, value=grades)



wb.save('./homework/scores2.xlsx')
wb.close