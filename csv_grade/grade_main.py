import csv
class Grade_manager:
    def __init__(self):
        pass
    def add_grade(self,name,math,english,physics,chemistry,history):
        field=["name","math","english","physics","chemistry","history"]
        with open("grades.csv","a",newline="") as csv_file:
            c_writer=csv.DictWriter(csv_file,field)
            if csv_file.tell()==0:
                c_writer.writeheader()
            c_writer.writerow({"name":name,"math":math,"english":english,"physics":physics,"chemistry":chemistry,"history":history})
            print("The student's grades were recorded.")
    def show_grades(self):
        with open("grades.csv","r",newline="") as csv_file:
            c_reader=csv.DictReader(csv_file)
            for row in c_reader:
                print(f"name:{row['name']} math:{row['math']} english:{row['english']} physics:{row['physics']} chemistry:{row['chemistry']} history:{row['history']}")
    def search_grade(self,name):
        with open("grades.csv","r",newline="") as csv_file:
            c_reader=csv.DictReader(csv_file)
            for row in c_reader:
                if name.lower() in row["name"].lower():
                    print(f"name:{row['name']} math:{row['math']} english:{row['english']} physics:{row['physics']} chemistry:{row['chemistry']} history:{row['history']}")
    def delete_grade(self,name):
        field=["name","math","english","physics","chemistry","history"]
        remaining_rows=[]
        with open("grades.csv","r",newline="") as csv_file:
            c_reader=csv.DictReader(csv_file)
            for row in c_reader:
                if name.lower()!=row["name"].lower():
                    remaining_rows.append(row)
        with open("grades.csv","w",newline="") as new_csv_file:
            c_writer=csv.DictWriter(new_csv_file,field)
            c_writer.writeheader()
            c_writer.writerows(remaining_rows)
            print(f"The grades you requested with name {name} has been deleted.")
    def average_grade(self):
        field=["name","math","english","physics","chemistry","history","average"]
        ave_rows=[]
        with open("grades.csv","r",newline="") as csv_file:
            c_reader=csv.DictReader(csv_file)
            for row in c_reader:
                grades=[float(row["math"]),float(row['english']),float(row['physics']),float(row['chemistry']),float(row['history'])]
                average=sum(grades)/len(grades)
                row['average']=round(average,2)
                ave_rows.append(row)
            ave_rows=sorted(ave_rows, key=lambda x: x['average'], reverse=True)
            for row in ave_rows:
                print(f"name:{row['name']} math:{row['math']} english:{row['english']} physics:{row['physics']} chemistry:{row['chemistry']} history:{row['history']} average:{row['average']}")
        with open("grades.csv","w",newline="") as new_csv_file:
            c_writer=csv.DictWriter(new_csv_file,field)
            c_writer.writeheader()
            c_writer.writerows(ave_rows)
def main():
    gr_manage=Grade_manager()
    while True:
        user=int(input("add grade=1 or show grades=2 or search grade=3 or delete grade=4 or average grade=5 or exit=0:"))
        if user==0:
            print("you went out.")
            break
        if user==1:
            name=input("enter student name:")
            math=float(input("enter math grade:"))
            english=float(input("enter english grade:"))
            physics=float(input("enter physics grade:"))
            chemistry=float(input("enter chemistry grade:"))
            history=float(input("enter history grade:"))
            gr_manage.add_grade(name, math, english, physics, chemistry, history)
        elif user==2:
            gr_manage.show_grades()
        elif user==3:
            name=input("Enter the desired name:")
            gr_manage.search_grade(name)
        elif user==4:
            name=input("Enter the desired name:")
            gr_manage.delete_grade(name)
        elif user==5:
            gr_manage.average_grade()
main()


        





