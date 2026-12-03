def total(marks):
    return sum(marks)

def percentage(marks):
    return sum(marks)/len(marks)

def grade(percentage):
    if percentage>=90:
        return "O"
    elif percentage>=80:
        return "A+"
    elif percentage>=70:
        return "A"
    elif percentage>50:
        return "B"
    elif percentage>=40:
        return "C"
    else:
        return "F"

    