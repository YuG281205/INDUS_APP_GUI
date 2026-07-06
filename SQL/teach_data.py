import pymysql

mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)
mycursor = mydb.cursor()
def insertTeacher(id,passw,name,courses,sub_id,branch):
    try:
        sql=f"""INSERT INTO teacher VALUES({id},'{passw}','{name}','{courses}',{sub_id},{branch})"""
        mycursor.execute(sql)
        mydb.commit()
    except pymysql.MySQLError as e:
        print(e)
        mydb.rollback()


insertTeacher(111,"DEEP111","DEEP PAUN","PSC",10001,"CSE")
insertTeacher(112,"DIPALI112","DIPLAI JITYA","CN",10002,"CSE")