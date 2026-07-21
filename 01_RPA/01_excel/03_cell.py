from openpyxl import Workbook

wb= Workbook()
sheet= wb.active
sheet.title='RPA Sheet'

#1. 특정 cell에 값 입력
sheet['A1']= 10
sheet['A2']= 20
sheet['A3']= 30

sheet['B1']= 40
sheet['B2']= 50
sheet['B3']= 60

#2. 특정 cell의 값 가져와서 출력해보기
print( sheet['A1'] )
print( sheet['A1'].value )
print( sheet['A5'].value ) #값이 없는 셀의 value : None

#3. 셀 접근할때. '셀이름' 대신 행열 위치번호(숫자)로 접근하기.. python과 다르게 1부터..
# row: 1,2,3...
# colum: A, B, C...
print( sheet.cell(row=1, column=1).value ) #'A1'
print( sheet.cell(row=1, column=2).value ) #'B1'

#4. 특정 셀 위치에 값 지정하는 것도 위치번호로 가능
sheet.cell(row=1, column=3, value=70) #C1 셀에 70 입력

#5. 셀번호를 이용할 때 장점. 반복문 처리 용이
import random
for n in range(1,11): #1~10 (1번)
    num= random.randint(0,100) # 0~100 까지의 랜덤 숫자
    sheet.cell(row=n, column=4, value=num)



#저장
wb.save('./01_excel/sample3.xlsx')
wb.close()