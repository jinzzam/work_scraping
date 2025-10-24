import pymysql

conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                db="atom",
                charset='utf8')

sql='insert into user(name, email) values(%s, %s)'

with conn:
    with conn.cursor() as cur:
        cur.execute(sql,('Jaehee','jaehee@example.com'))
        cur.execute(sql,('Jeongeun','jeongeun@example.com'))
        conn.commit()