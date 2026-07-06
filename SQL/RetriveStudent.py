import pymysql

mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)

mycursor = mydb.cursor()
def retrive_sid(t_id):
    sql = f"select s_id from student where en1_tid={t_id} or en2_tid={t_id}"
    mycursor.execute(sql)
    res=mycursor.fetchall()
    for x in res:
        yield x[0]
def retrive_sname(t_id):
    sql = f"select s_name from student where en1_tid={t_id} or en2_tid={t_id}"
    mycursor.execute(sql)
    res = mycursor.fetchall()
    for x in res:
        yield x[0]
# for x in retrive_sname(112):
#     print(x)
# print(retrive_sid(112))
# print(retrive_sname(112))