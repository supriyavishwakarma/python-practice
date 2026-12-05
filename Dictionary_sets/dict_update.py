student = {"name": "supriya", "cgpa": 9.6}

print(student.get("name"))
print(student.get("age"))      #key missing: returns None
# print(student["age"])        #key missing: KeyError

student.update({"city": "Delhi", "cgpa": 9.8})
print(student)