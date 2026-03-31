import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Admin@123",
    database="Test"
)

cursor = connection.cursor()
cursor.execute(""" 
    SELECT students.name, courses.course_name
    FROM enrollments
    JOIN students ON enrollments.student_id = students.id
    JOIN courses ON enrollments.course_id = courses.id
               
""")

rows = cursor.fetchall()
for row in rows:
    print(row)

connection.close()
