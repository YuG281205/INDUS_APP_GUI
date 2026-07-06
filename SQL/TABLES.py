import pymysql

mydb = pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)

mycursor = mydb.cursor()
try:
    sql1="""CREATE TABLE IF NOT EXISTS teacher(
            t_id INT PRIMARY KEY,
            t_password varchar(35),
            t_name VARCHAR(25),
            courses VARCHAR(15),
            sub_id INT
            )"""

    sql = """
    CREATE TABLE IF NOT EXISTS student(
        s_id INT PRIMARY KEY,
        s_name VARCHAR(50),
        password varchar(35),
        enrolled_course VARCHAR(15),
        enrolled_subject1 VARCHAR(15),
        en1_tid int,
        enrolled_subject2 VARCHAR(15),
        en2_tid int,
        fees FLOAT,
        branch VARCHAR(15),
        foreign key (en1_tid) references teacher(t_id),
        foreign key (en2_tid) references teacher(t_id)   
    )
    """

    sql2=""" alter table teacher add column branch varchar(15); """
    sql3 = """ create table lecture(L_ID INT PRIMARY KEY AUTO_INCREMENT,L_TID INT,L_DATE DATE ,
                FOREIGN KEY (L_TID) REFERENCES TEACHER(t_id));"""

    sql4 = """create table attendance(att_id int primary key auto_increment, s_id int ,l_date varchar(15),Value boolean,course varchar(15),
                foreign key (s_id) references student (s_id) )"""
    # mycursor.execute(sql1)
    # mycursor.execute(sql)
    # mycursor.execute(sql2)
    mycursor.execute(sql3)
    # mycursor.execute(sql4)




except pymysql.MySQLError as e:
    print(e)
    mydb.rollback()
