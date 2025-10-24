import pymysql

conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                charset='UTF=8')

with conn:
    with conn.cursor() as cur:
        cur.execute('CREATE DATABASE atom')
        conn.commit()