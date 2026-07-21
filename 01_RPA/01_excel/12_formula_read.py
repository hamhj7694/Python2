from openpyxl import load_workbook
wb= load_workbook('./01_excel/sample5.xlsx')
sheet= wb.active

#각 줄의 모든 셀 값들을 읽어오기
for row in sheet.values:
    for cell in row:
        print(cell, end=" ")
    print()
print('-'*30)

# 셀에 수식이 있으면, 수식 자체가 읽어짐... 업무에서는 계산된 값이 필요함..
# 엑셀 파일을 읽을 때.. 데이터 값으로만 읽어닭라는 설정 필요!

wb2= load_workbook('./01_excel/sample5.xlsx', data_only=True)
sheet2= wb2.active
for row in sheet2.values:
    for cell in row:
        print(cell, end=' ')
    print()
print()

# 엑셀파일을 프로그램으로 만들고 읽으면 수식값이 None.으로 읽어짐...
# 사람이 한번은 그 엑셀파일을 직접 확인한 후 저장해야 올바로 SUM등 계산된 거까지 확인 가능