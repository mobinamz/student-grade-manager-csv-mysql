import mysql.connector as sql
def get_connection():
    return sql.connect(user="root",host="localhost",passwd="",database="student_manager")

def create_database():
    c=sql.connect(user="root",host="localhost",passwd="")
    try:
        cu=c.cursor()
        cu.execute("create database if not exists student_manager")
        print("database created.")
    except Exception as e:
        c.rollback()
        print("database created error.",e)
    finally:
        cu.close()
        c.close()

def create_table():
    c=get_connection()
    try:
        cu=c.cursor()
        cu.execute("create table if not exists students(id int auto_increment primary key, name varchar(50), math float, english float, physics float, chemistry float, history float)")
        print("table created.")
    except Exception as e:
        c.rollback()
        print("table created error.",e)
    finally:
        cu.close()
        c.close()



