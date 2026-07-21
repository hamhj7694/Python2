from openpyxl import load_workbook
wb= load_workbook('./01_excel/sample4.xlsx')
sheet= wb.active

#한 줄 삭제
sheet.delete_rows(8)

# 여러 줄 삭제
sheet.delete_rows(2,4) #2번 줄 부터 4명의 학생 데이터 삭제

# 칸 삭제
sheet.delete_cols(2)
# sheet.delete_cols(1,2)/

wb.save('./01_excel/sample4_delete.xlsx')
wb.close()