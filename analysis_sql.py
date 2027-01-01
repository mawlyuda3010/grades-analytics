import sqlite3

students_dict= {
    "name": ["Anna", "Ben", "Eva", "Sergey", "Lena","Myrry","Mawwi","Seri","Jeri","Peri","Jemi","Garry","Tanya","Wanya","Anya"],
    "city": ["Ashgabat", "Mary", "Ashgabat", "Mary", "Ashgabat","Balkan","Ahal","Lebap","Dashoguz","Ashgabat","Balkan","Ahal","Lebap","Dashoguz","Ahal"],
    "class_number":[5,6,7,8,9,10,11,12,5,6,7,8,9,10,11],
    "math": [3, 3, 4, 2, 3,5,4,5,4,2,3,4,5,5,2],
    "physics":[3,2,3,4,5,2,2,3,4,5,4,2,3,4,5]
}


rows = list(zip(
    students_dict["name"],
    students_dict["city"],
    students_dict["class_number"],
    students_dict["math"],
    students_dict["physics"]
))


con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.execute("CREATE TABLE students (name TEXT, city TEXT, class_number INTEGER, math INTEGER, physics INTEGER)")
cur.executemany("INSERT INTO students VALUES (?, ?, ?, ?, ?)", rows)


print("--- 1. Average grades by city ---")
query_1 = """
SELECT city, ROUND(AVG(math), 2), ROUND(AVG(physics), 2)
FROM students
GROUP BY city;
"""
for row in cur.execute(query_1):
    print(row)
print()


print("--- 2. Failing students (grade < 3) ---")
query_2 = """
SELECT name, city, math, physics
FROM students
WHERE math < 3 OR physics < 3;
"""
for row in cur.execute(query_2):
    print(row)
print()

print("--- 3. Top 3 students ---")
query_3 = """
SELECT name, math, physics, (math + physics) AS total
FROM students
ORDER BY total DESC, name ASC
LIMIT 3;
"""
for row in cur.execute(query_3):
    print(row)

con.close()
    
