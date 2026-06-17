class StudentMarks:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def average(self): 
        if(len(self.marks)==0):
            print("no average for empty list")
        else:
            total=len(self.marks)
            sum=0
            for i in self.marks:
               sum=i+sum
            average=sum/total
            print(f"the average of {self.name} marks is {average}")

result=StudentMarks("Hadia",[])
average_marks=result.average()

