import pymysql
from RetriveStudent import retrive_sid
from FillAttendance import fillAttendance
from RetriveCourse import tt_retriveCourse
mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)
mycursor = mydb.cursor()

def lec_date(t_id , date):
    sql = f"insert into Lecture (l_tid,l_date) values({t_id},'{date}')"
    x = retrive_sid(111)
    y=tt_retriveCourse(t_id)
    for i in x:
        fillAttendance(i,date,val=0,course=y)
    mycursor.execute(sql)
    mydb.commit()


# lec_date(111,'2025-10-5')