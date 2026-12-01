schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

busiest_day = ""
most_courses = 0

for day, courses in schedule.items():
    if len(courses) > most_courses:
        busiest_day = day
        most_courses = len(courses)

print(f"Busiest day: {busiest_day} ({most_courses} courses)")

course = input("Enter course: ")

count = 0
for courses in schedule.values():
    if course in courses:
        count += 1
        
print(f"{course}: {count} days")
