import pymysql

conn = pymysql.connect(host='localhost',
                user='bts',
                passwd='1234',
                db="atom",
                charset='utf8')

sql='''CREATE TABLE user (
    id int(11) not null auto_increment primary key,
    name varchar(20),
    email varchar(50)
    )
    '''

with conn:
    with conn.cursor() as cur:
        cur.execute(sql)
        for data in cur:
            print(data)