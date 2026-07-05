class student_manage:
    def __init__(self):    
       self.st = {}
    def add_student(self):
       name = input("students name = ")    
       nomre = float(input("students grade = "))
       if name in self.st:
           print("Alredy registered!!")
       else:
           self.st[name]=nomre
           print(f"\n{name} Added!")
    def show_all(self):
         for name,nomre in self.st.items():
            print(f"\n{name}: {nomre}")
    def search(self):
        name1=input("name!= ")
        if name1 in self.st:
          print(f"\n{name1}:{self.st[name1]}")
        else :
            print("\n invalid name!!")   
    def delete(self):
        name2 = input("steudents name  = ")
        if name2 in self.st :
            del self.st[name2]
            print(f"\n {name2} , removed!!")
        else:
            print("\n doesnt exist!!")

def menu():
     print('''
          1 = add student
          2 = show all
          3 = search
          4 = delete
          5 = exit ''')
     
student=student_manage()

while True:
    menu()
    e = int(input("choose number = "))
    if e == 1:
        student.add_student()
    elif e == 2:
        student.show_all()
    elif e == 3:
        student.search()
    elif e == 4:
        student.delete()
    elif e == 5:
        print("goodbay!")
        break