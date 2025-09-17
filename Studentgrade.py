# Grade of a student

sub1 = 78
sub2 = 85
sub3 = 92
sub4 = 74
sub5 = 88

percentage = ((sub1+sub2+sub3+sub4+sub5)/500)*100


if percentage >=90:
    
    print("The Student Grade is A+")

elif percentage >=80:
    print("The Student Grade is A")

elif percentage >=70:
    print("The Student Grade is B")

elif percentage >=60:
    print("The Student Grade is C")

elif percentage >=50:
    print("The Student Grade is D")

else:
    print("The Student Grade is F")

print( " Total Marks Scored=")
print(sub1 + sub2 + sub3 + sub4+ sub5)

print("Percentage=")
print(((sub1 + sub2 + sub3 + sub4+ sub5)/500)*100)