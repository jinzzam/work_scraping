import requests
from bs4 import BeautifulSoup
import csv

url="https://finance.naver.com/sise/sise_market_sum.nhn?sosok=0&page="

filename="코스피_시가총액1-50위(5).csv"
# f = open(filename, "w", encoding="utf-8")
# sig는 엑셀에서 열 때 한글 깨짐 방지
# newline="" : 엔터 방지
f = open(filename, "w", encoding="utf-8-sig", newline="")
writer = csv.writer(f)
# title = "N	종목명	현재가	전일비	등락률	액면가	시가총액	상장주식수	외국인비율	거래량	PER	ROE"
title = "N	종목명	현재가	전일비	등락률	액면가	시가총액	상장주식수	외국인비율	거래량	PER	ROE".split("\t")
print(type(title))
writer.writerow(title)

# for page in range(1, 3):
for page in range(1, 2):
    # res = requests.get(url+page)
    res = requests.get(url+str(page))
    res.raise_for_status()
    soup = BeautifulSoup(res.text, "html.parser")
    
    data_rows = soup.find("table", attrs={"class":"type_2"}).find("tbody").find_all("tr")
    for row in data_rows:
        columns = row.find_all("td")
        # print("@# len=>", len(columns))
        if len(columns) == 1: 
            continue    # 의미 없는 데이터는 skip
        # data = [column.get_text() for column in columns]
        data = [column.get_text().strip() for column in columns]
        # print(data)
        writer.writerow(data)