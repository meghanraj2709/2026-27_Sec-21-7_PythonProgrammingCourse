#program to demonstrate single inheritance
class person:
    def __init__(self,name):
        self.name = name
    
    def show(self):
        print("Name:", self.name)
        
class Student(person):
    def __init__(self,name, course):
        person.__init__(self, name)
        self.course = course
        
    def show_course(self):
        print("Course:", self.course)

s = Student("Meghan", "Cyber")
s.show()
s.show_course()