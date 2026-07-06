import pymysql


conn = pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647"
)
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS indusapp")


