import requests
from bs4 import BeautifulSoup
import pymysql

url="https://kin.naver.com/search/list.naver?query=%ED%8C%8C%EC%9D%B4%EC%8D%AC"

response = requests.get(url)
naver_value = []

if response.status_code == 200:
    html = response.text
    soup = BeautifulSoup(html, 'html.parser') #lxml 파싱할때 사용가능(pip install lxml)
    ul = soup.select_one("ul.basic1")
    titles = ul.select("li > dl > dt > a")
    for title in titles:
        # print(title.get_text())
        naver_value.append(title.get_text())
else:
    print(response.status_code)


conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                db="atom",
                charset='utf8')

sql='''CREATE TABLE naver_know (
    id int(10) not null auto_increment primary key,
    title varchar(200),
    regdate datetime default now()
    )
    '''

sql2='insert into naver_know(title) values(%s)'

print(naver_value)

with conn:
    with conn.cursor() as cur:
        cur.execute(sql)
        for data in cur:
            print(data)
        cur.executemany(sql2, naver_value)
        conn.commit()