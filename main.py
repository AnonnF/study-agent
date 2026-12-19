from data_loader import load_courses

courses = load_courses()

print(type(courses))
print(courses["ACA"]["course_name"])
print(courses["ACA"]["lectures"]["3"]["title"])