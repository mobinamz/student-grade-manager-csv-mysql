from db_grade import get_connection
import pandas as pd 
def add_student(name,math,english,physics,chemistry,history):
    c=get_connection()
    try:
        cu=c.cursor()
        query="insert into students(name,math,english,physics,chemistry,history)values(%s,%s,%s,%s,%s,%s)"
        value=(name,math,english,physics,chemistry,history)
        cu.execute(query,value)
        print(f"student grade added with id {cu.lastrowid}.")
        c.commit()
    except Exception as e:
        c.rollback()
        print("student grade added error.",e)
    finally:
        cu.close()
        c.close()

def show_students():
    c=get_connection()
    cu=c.cursor()
    cu.execute("select * from students")
    for i in cu:
        print(i)
    cu.close()
    c.close()

def search_student(name):
    c=get_connection()
    cu=c.cursor()
    cu.execute("select * from students where name=%s",(name,))
    for i in cu:
        print(i)
    cu.close()
    c.close()

def delete_student(name):
    c=get_connection()
    try:
        cu=c.cursor()
        cu.execute("delete from students where name=%s",(name,))
        print(f"student gardes deleted with name {name}.")
        c.commit()
    except Exception as e:
        c.rollback()
        print("student grades deleted error.",e)
    finally:
        cu.close()
        c.close()

def average_grade_student():
    c=get_connection()
    df=pd.read_sql("select * from students",c)
    df["average"]=df[["math","english","physics","chemistry","history"]].mean(axis=1)
    df=df.sort_values(by="average",ascending=False)
    print(f"student average:\n{df}")

