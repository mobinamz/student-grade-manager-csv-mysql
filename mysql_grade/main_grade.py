from db_grade import create_database, create_table
from crud_grade import add_student, show_students, search_student, delete_student, average_grade_student
def main():
    while True:
        user=int(input("create database=1 or create table=2 or add student=3 or show students=4 or search student=5 or delete student=6 or average grade student=7 or exit=0:"))
        if user==0:
            print("you went out.")
            break
        if user==1:
            create_database()
        elif user==2:
            create_table()
        elif user==3:
            name=input("enter student name:")
            math=float(input("enter math grade:"))
            english=float(input("enter english grade:"))
            physics=float(input("enter physics grade:"))
            chemistry=float(input("enter chemistry grade:"))
            history=float(input("enter history grade:"))
            add_student(name, math, english, physics, chemistry, history)
        elif user==4:
            show_students()
        elif user==5:
            name=input("Enter the desired name:")
            search_student(name)
        elif user==6:
            name=input("Enter the desired name:")
            delete_student(name)
        elif user==7:
            average_grade_student()
if __name__=="__main__":
    main()
            

            