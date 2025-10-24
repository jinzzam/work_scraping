import pymysql

conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                charset='utf8')

sql="show databases"

with conn:
    with conn.cursor() as cur:
        cur.execute(sql)
        for data in cur:
            print(data)