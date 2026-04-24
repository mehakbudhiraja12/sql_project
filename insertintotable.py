from database import pool,conn

try:
    sql='''
insert into students(student_id,first_name,last_name,email,gender,date_of_birth,major,enrollment_year,gpa)
values(%s,%s,%s,%s,%s,%s,%s,%s,%s)
'''

    pool.execute(sql,(1001,"mehak","budhiraja","mehak@gmail.com","female","2003-12-12","cs",2022,9.8))
    conn.commit()
    print("done")


except Exception as err:
    print(f"error: {err}")