class Student:
    def __init__(self,fullname,course,age,feespaid):
        self.fullname =fullname
        self.course = course
        self.age = age
        self.feespaid = feespaid


Student1 =Student("Immanuel Ushindi","MIT",18,50000)
print(Student1.fullname,Student1.course,Student1.age,Student1.feespaid)
print()

Student2 = Student("Marcus Ellis","Data Science",19,5000)
print(Student2.fullname,Student2.course,Student2.age,Student2.feespaid)
print()

Student3 = Student("Grace Amani","Cyber Security",17,55000)
print(Student3.fullname,Student3.course,Student3.age,Student3.feespaid)
print()
