def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
grades = []
scores = [95, 45, 78, 82, 60]
for score in scores:
    grades.append(get_grade(score))
print (grades)