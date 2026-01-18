print("STUDENT PERFORMANCE PERDICTION SYSTEM")
stud_name=input("Enter the name :")
stud_mark=int(input("Enter the mark out 100:"))
stud_attendance=int(input("enter the attendance(%):"))
stud_studyhours=int(input("enter the studyhours:"))
if(stud_mark>=80 and stud_attendance>=70 and stud_studyhours>=3):
    {
    print(stud_name+"'s is performance 'Excellent'")
    }
elif(stud_mark>=60 and stud_attendance>=60):
    {
    print(stud_name+"'s is performance 'Good'")
    }
elif(stud_mark>=50):
    {
    print(stud_name+"'s is performance 'Average'")
    }
else:
    {
    print(stud_name+"'s is performance 'Poor'")
    }
