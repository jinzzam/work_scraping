import pymysql

conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                db="atom",
                charset='utf8')

sql='drop table if exists user'

with conn:
    with conn.cursor() as cur:
        cur.execute(sql)
        for data in cur:
            print(data)