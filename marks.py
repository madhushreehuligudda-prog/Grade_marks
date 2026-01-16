def calculate_average(marks):
    return sum(marks)/len(marks)

if (calculate_average)>=90:
    print("Grade A")
elif(calculate_average)>=75:
    print("Grade B")
elif(calculate_average)>=50:
    print("Grade C")
else:
    print("Fail")
    
if __name__=="__main__":
    marks=float(input("Enter marks:"))
    average=calculate_average(marks)
    print("Average marks and Grade:",average)
        