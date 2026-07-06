import pymysql

mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)
mycursor = mydb.cursor()
def fillAttendance(s_id,date,val,course):
    sql = f"INSERT INTO attendance (s_id, l_date,`Value`,course) VALUES ({s_id}, '{date}',{val},'{course}')"
    mycursor.execute(sql)
    mydb.commit()

def updateAttendance(s_id,value,date,course):
    sql = f"UPDATE ATTENDANCE SET value={value} where s_id = {s_id} and l_date ='{date}' and course='{course}'"
    mycursor.execute(sql)
    mydb.commit()

