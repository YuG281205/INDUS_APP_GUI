import pymysql

mydb = pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)

id1 = []
name = []
mycursor = mydb.cursor()

def facultyRetrive1(id):
    sql = f"select en1_tid,en2_tid from student where s_id={id}"
    mycursor.execute(sql)
    result = mycursor.fetchall()
    global id1
    n = len(result)
    for x in result:
        id1.append(x[0])
        id1.append(x[1])
    for y in id1:
        sql = f"select t_name from teacher where t_id={y}"
        mycursor.execute(sql)
        res = mycursor.fetchone()
        if res:
            name.append(res[0])
    return name[0]

def facultyRetrive2(id):
    sql = f"select en1_tid,en2_tid from student where s_id={id}"
    mycursor.execute(sql)
    result = mycursor.fetchall()
    global id1
    n = len(result)
    for x in result:
        id1.append(x[0])
        id1.append(x[1])
    for y in id1:
        sql = f"select t_name from teacher where t_id={y}"
        mycursor.execute(sql)
        res = mycursor.fetchone()
        if res:
            name.append(res[0])
    return name[1]
def t_nameRetrive(id):
        sql = f"select t_name from teacher where t_id={id}"
        mycursor.execute(sql)
        res = mycursor.fetchone()
        if res:
            name.append(res[0])
        return name[0]
# x = facultyRetrive1(276)
# y = facultyRetrive2(276)
# print(x)
# print(y)
# x=t_nameRetrive(111)
# print(x)
