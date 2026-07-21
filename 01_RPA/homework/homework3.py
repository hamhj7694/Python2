import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

First_Name = '함'
Last_Name = '형준'
Subject = '자동화 지배 완료! 컴퓨터 그까이거 아무고토 아니네~ 쯧'
#--------------------------------------------

options= Options()
options.add_experimental_option('detach', True)

chrome= webdriver.Chrome(options)
chrome.get('https://www.w3schools.com')

chrome.maximize_window()

LEARN_btn= chrome.find_element(By.XPATH, '//*[@id="main"]/div[2]/div/div[1]/a[1]')
LEARN_btn.click()

HOW_TO_btn= chrome.find_element(By.XPATH, '//*[@id="subtopnav"]/a[12]')
HOW_TO_btn.click()

Contact_Form_btn= chrome.find_element(By.XPATH, '//*[@id="leftmenuinnerinner"]/a[120]')
Contact_Form_btn.click()

#------------------

F_Name= chrome.find_element(By.XPATH, '//*[@id="fname"]')
F_Name.send_keys(First_Name)

L_Name= chrome.find_element(By.XPATH, '//*[@id="lname"]')
L_Name.send_keys(Last_Name)

country1= chrome.find_element(By.XPATH, '//*[@id="country"]')
country1.click()
country2= chrome.find_element(By.XPATH, '//*[@id="country"]/option[3]')
country2.click()

subject= chrome.find_element(By.XPATH, '//*[@id="main"]/div[3]/textarea')
subject.send_keys(Subject)

time.sleep(2)

Submit= chrome.find_element(By.XPATH, '//*[@id="main"]/div[3]/a')
Submit.click()