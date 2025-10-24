import pymysql

conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                db="atom",
                charset='utf8')

sql='select * from user order by name'

with conn:
    with conn.cursor() as cur:
        cur.execute(sql)
        result = cur.fetchall()
        for data in result:
            print(data)