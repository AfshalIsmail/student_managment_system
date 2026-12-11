# ------Students Managment System-------
students=[]
while True:
    print( 1," Add student")
    print(2,"view student")
    print(3,"search student")
    print(4,"delete student")
    print(5,"average calculation")
    print(6,"Count of students")
    print(7,"Topper student")
    print(8,"update student record")
    print(9,"Sort students")
    print(10,"see if failed/Passed by roll _no input")
    print(11,"Total Failed/Passed Students")
    print(12,"lowest marks")
    print(13,"Final report")
    


    choice=input("enter your choice")


    if choice=="1":
        roll_no=int(input("Enter your roll no"))
        Duplicate=False

        for student in students:
            if student['Roll']==roll_no:
                Duplicate=True
                break


        if Duplicate:
                    print ("Duplicate found")
        else:            
            name=input("Enter your name")
            marks=int(input("Enter your marks"))
            if marks>=90:
                grade="A"
            elif marks>=80:
                grade="B"
            elif marks>=70:
                grade="C"
            elif marks>=60:
                grade ="D"
            elif marks>=50:
                grade="E"
            elif marks<50:
                grade="F"
    
            student={
            "Roll":roll_no,
            "Name":name,
             "Marks":marks,
            "Grades":grade
             }
    
            students.append(student)
            with open("student.txt","w") as f:
              f.write(str(students))
              print("Student added successfully")
        

    elif choice=="2":
        if len(students)==0:
              print("No students record founded")
        else:
            print("|n===students record====\n")
            for student in students:
              print(f"Roll_no:{student['Roll']}")
              print(f"Name:{student['Name']}")
              print(f"Marks:{student['Marks']}")
              print(f"Grades:{student['Grades']}")
              print("---------------")

    elif choice=="3":
        search_roll=int(input("Enter your roll no to search"))
        found=False
        for student in students:
          if student['Roll']==search_roll:
            print(f"Roll_no:{student['Roll']}")
            print(f"Name:{student['Name']}")
            print(f"Marks:{student['Marks']}")
            print(f"Grades:{student['Grades']}")
            found=True
            break
          
        if not found:
              print("Student not found")
            
    elif choice=="4":
        search_roll=int(input("Enter your roll no to delete"))
        Deleted=False
        for i,student in enumerate(students):
          if student['Roll']==search_roll:
            students.pop(i)
            Deleted=True
          print("Student deleted successfully")
          break

        if not Deleted:
             print("Student not deleted")

        with open("student.txt","w") as f:
           for j,student in enumerate(students):
               f.write(str(students))

    elif choice=="5":
       total_marks=0

       for student in students:
               total_marks=total_marks+student['Marks']
        
               Average=total_marks/len(students)
       print(Average)
       
        
       for student in students:
               if student["Marks"]>=Average:
                print("Student Name",student['Name'])
                print("Student Roll_no",student['Roll'])
                print("Student marks",student['Marks'])

    elif choice=="6":
            count=0
            for student in students:
               count=count+1
            
            print("Total count:",count)
            
    elif choice=="7":
        Topper=students[0]
        for student in students:
            if student['Marks']>Topper['Marks']:
                Topper=student
        print("Topper roll_no",Topper['Roll'])
        print("Topper Name",Topper['Name'])
        print("Topper marks",Topper['Marks'])
        print("Topper Grades",Topper['Grades'])
             
    elif choice=="8":
        search_roll=int(input("Enter your roll no to updte:"))
        new_marks=int(input("Enter new marks")) 
        new_Name=input("Enter new Name")
        if new_marks>=90:
            grade="A"
        elif new_marks>=80:
            grade="B"
        elif new_marks>=70:
            grade="C"
        elif new_marks>=60:
            grade="D"
        elif new_marks>=50:
            grade="E"
        elif new_marks<50:
            grade="F"
        for student in students:
          if student['Roll']==search_roll:
            student.update({"Marks":new_marks,"Name":new_Name,"Grades":grade})

        with open("student.txt","w") as f:
            for student in students:
                f.write(str(students))
  
    elif choice=="9" :
        for student in students:
           students=sorted(students,key=lambda student:student['Marks'], reverse=True)

        print(students)
            

        with open("student.txt","w") as f:
            f.write(str(students))

            
    elif choice=="10":
        search_roll=int(input("check pass or fail by roll"))
        Found=False
        for student in students:
            if student['Roll']==search_roll:
                Found=True
                if student['Marks']>=40:
                    print("Roll_no",search_roll,"Passed")

                else:
                    print("Failed")
                
    elif choice=="11":
        Passed=0
        Failed=0
        for student in students:
            if student['Marks'] >=50:
                Passed +=1
            else:
                Failed+=1
        print("Total passed:",Passed)
        print("Total Failed:",Failed)   

     
    elif choice=="12":
        lowest=students[0]
        for student in students:
            if student["Marks"]<lowest["Marks"]:
                lowest=student
        print("Lowest MArks",lowest['Marks'])
        print("Lowest Student",lowest["Name"])
        print("Lowest Grade",lowest["Grades"])
   
    elif choice=="13":
        total_marks=0
        Passed=0
        Failed=0
        
        
        for student in students:
            total_marks=total_marks=student['Marks']

            if student["Marks"]>50:
                Passed+=1
            else:
                Failed+=1
        Average=total_marks/len(students)
        lowest=min(students, key=lambda student:student['Marks'])
        count=len(students)
        highest=max(students,key=lambda student:student['Marks'])
        print("Total students",count)
        print("Average of class",Average)
        print("Lowest of class",lowest)
        print("Total passed",Passed)
        print("Total Failed",Failed)
        print("Highest",highest)
        
  



     