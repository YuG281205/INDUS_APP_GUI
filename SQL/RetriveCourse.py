import pymysql

mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)

mycursor = mydb.cursor()
def retriveCourse(id):
    sql = f"select branch from student where s_id={id} "
    mycursor.execute(sql)
    result=mycursor.fetchall()
    if not result:
        return "No course found"

    course_map = {
        "CSE": "Computer Science Engineering",
        "ECE": "Electronics and Communication Engineering",
        "ME": "Mechanical Engineering",
        "CE": "Civil Engineering",
        "EE": "Electrical Engineering"
    }

    courses = []
    for row in result:
        code = str(row[0]).upper()  # normalize to uppercase
        courses.append(course_map.get(code, code))  # if not found, keep code

    return ", ".join(courses)
def t_retriveBranch(id):
    sql = f"select branch from teacher where t_id={id} "
    mycursor.execute(sql)
    result=mycursor.fetchall()
    if not result:
        return "No course found"

    course_map = {
        "CSE": "Computer Science Engineering",
        "ECE": "Electronics and Communication Engineering",
        "ME": "Mechanical Engineering",
        "CE": "Civil Engineering",
        "EE": "Electrical Engineering"
    }

    courses = []
    for row in result:
        code = str(row[0]).upper()  # normalize to uppercase
        courses.append(course_map.get(code, code))  # if not found, keep code

    return ", ".join(courses)

def t_retriveCourse(id):
    sql = f"select courses from teacher where t_id={id} "
    mycursor.execute(sql)
    result=mycursor.fetchall()
    if not result:
        return "No course found"
    courses = []
    map={
        "PSC":"PROGRAMMING FOR SCIENTIFIC COMPUTING",
        "CN":"COMPUTER NETWORK"
    }
    for row in result:
        code=str(row[0]).upper()
        courses.append(map.get(code,code))
    return ", ".join(courses)

def tt_retriveCourse(id):
    sql = f"select courses from teacher where t_id={id} "
    mycursor.execute(sql)
    result=mycursor.fetchall()
    if not result:
        return "No course found"
    courses = []
    map={
        "PSC":"PSC",
        "CN":"CN"
    }
    for row in result:
        code=str(row[0]).upper()
        courses.append(map.get(code,code))
    return ", ".join(courses)

def stud_enCourse1(s_id):
    sql  = f"select enrolled_subject1 from student where s_id={s_id}"

    mycursor.execute(sql)

    l1=[]
    res = mycursor.fetchone()
    for i in res:
        l1.append(i)
    return l1[0]

def stud_enCourse2(s_id):
    sql1 = f"select enrolled_subject2 from student where s_id={s_id}"
    mycursor.execute(sql1)
    l1 = []
    res1 = mycursor.fetchone()
    for j in res1:
        l1.append(j)
    return l1[0]
# print(stud_enCourse1(276))
# print(stud_enCourse2(276))


