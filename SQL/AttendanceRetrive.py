import pymysql

mydb = pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)
mycursor = mydb.cursor()

def attPSC(s_id):
    sql = f"select count(att_id) from attendance where s_id={s_id} and course= 'PSC' and value=1;"
    mycursor.execute(sql)
    res = mycursor.fetchone()
    for x in res:
        return x

def attCN(s_id):
    sql = f"select count(att_id) from attendance where s_id={s_id} and course= 'CN' and value=1;"
    mycursor.execute(sql)
    res = mycursor.fetchone()
    for x in res:
        return x

def totalPSC(s_id):
    sql = f"select count(att_id) from attendance where s_id={s_id} and course = 'PSC';"
    mycursor.execute(sql)
    res = mycursor.fetchone()
    for x in res:
        return x

def totalCN(s_id):
    sql = f"select count(att_id) from attendance where s_id={s_id} and course = 'CN';"
    mycursor.execute(sql)
    res = mycursor.fetchone()
    for x in res:
        return x
# x=totalCN(276)
# print(x)
