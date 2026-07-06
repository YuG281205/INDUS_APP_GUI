import pymysql

mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)
mycursor = mydb.cursor()
def insertStudent(id,name,passw,program,en1,t1,en2,t2,fees,branch):
    try:
        sql=f"""INSERT INTO student VALUES({id},'{name}','{passw}','{program}','{en1}',{t1},'{en2}',{t2},{fees},'{branch}')"""
        mycursor.execute(sql)
        mydb.commit()
    except pymysql.MySQLError as e:
        print(e)
        mydb.rollback()


#insertStudent(276,"yug","YuG@#123","B-TECH","CN",111,"PSC",112,125000.00,"CSE")
# insertStudent(250,"vivek","vivek@#123","B-TECH","CN",111,"PSC",112,125000.00,"CSE")
# insertStudent(266,"manav","manav@#123","B-TECH","CN",111,"PSC",112,125000.00,"CSE")
#insertStudent(278,"laksh","laksh@#123","B-TECH","CN",111,"PSC",112,125000.00,"CSE")
