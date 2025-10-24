import pymysql

conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                db="atom",
                charset='utf8')

sql='delete from user where name = %s'

with conn:
    with conn.cursor() as cur:
        cur.execute(sql,('Jaehee'))
        conn.commit()
        print(cur.rowcount, "rows deleted")