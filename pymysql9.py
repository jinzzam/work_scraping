import pymysql

conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                db="atom",
                charset='utf8')

sql='update user set email = %s where email = %s'

with conn:
    with conn.cursor() as cur:
        cur.execute(sql,('jaehee@test.com','jaehee@example.com'))
        conn.commit()