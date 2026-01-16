def calculate_average(marks):
    avg=sum(marks)/len(marks)
    return avg

def Grade(avg):
        if avg>=90:
            Grade='A'
        elif avg>=75:
            Grade='B'
        elif avg>=50:
            Grade='C'
        else:
             Grade='F'
        return Grade

if __name__=="__main__":
    marks=[80,90,80,60]
    average=calculate_average(marks)
    grade=Grade(average)
    print("Average marks :",average)
    print("Grade :",grade)

        