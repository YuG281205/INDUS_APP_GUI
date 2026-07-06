import pymysql

mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)

mycursor = mydb.cursor()
def checkStudent(id,passw):
    mycursor.execute(f"select *from student where s_id ={id} and password='{passw}'")
    result=mycursor.fetchall()

    for x in result:
        if x is not None:
            return True
def checkTeacher(id,passw):
    mycursor.execute(f"select *from teacher where t_id ={id} and t_password='{passw}'")
    result=mycursor.fetchall()

    for x in result:
        if x is not None:
            return True

# print(checkTeacher(111,"DEEP111"))
# print(checkStudent(276,"YuG@#123"))