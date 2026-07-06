import pymysql

mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)
mycursor = mydb.cursor()

def retriveDate(t_id):
    sql = f"select l_date from lecture where l_tid={t_id}"
    mycursor.execute(sql)
    res = mycursor.fetchall()
    for x in res:
        yield str(x[0])

# for x in retriveDate(111):
#     print(x)