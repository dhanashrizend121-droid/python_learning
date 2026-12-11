print("______Student marks calcultor______")
name = input("Enter student name:")

sub1 =  float(input("Enter communication marks"))
sub2 = float(input("Enter machine learning marks"))
sub3 = float(input("Enter Data Science marks"))
sub4 = float(input("Enter python marks"))

total = sub1 + sub2 + sub3 + sub4
percentage = (total/400)*100

print("____STUDENT RESULT_____")

print("Name:",name)
print("Total Marks:",total)
print("percentage:",percentage,"%")