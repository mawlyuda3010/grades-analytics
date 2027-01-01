

import pandas as pd

data = {
    "name": ["Anna", "Ben", "Eva", "Sergey", "Lena","Myrry","Mawwi","Seri","Jeri","Peri","Jemi","Garry","Tanya","Wanya","Anya"],
    "city": ["Ashgabat", "Mary", "Ashgabat", "Mary", "Ashgabat","Balkan","Ahal","Lebap","Dashoguz","Ashgabat","Balkan","Ahal","Lebap","Dashoguz","Ahal"],
    "class_number":[5,6,7,8,9,10,11,12,5,6,7,8,9,10,11],
    "math": [3, 3, 4, 2, 3,5,4,5,4,2,3,4,5,5,2],
    "physics":[3,2,3,4,5,2,2,3,4,5,4,2,3,4,5]
}

df = pd.DataFrame(data)
df.to_csv("students.csv", index=False)
df = pd.read_csv("students.csv")

print("--- Table of students ---")
print(df, "\n")
print("--- 1. Average grades by city ---")
city_avg = df.groupby("city")[["math", "physics"]].mean().round(2)
print(city_avg, "\n")

print("--- 2. Failing students (grade < 3) ---")
failing_students = df[(df["math"] < 3) | (df["physics"] < 3)]
print(failing_students[["name", "city", "math", "physics"]], "\n")

print("--- The average grade ---")
print("Average math grade:", round(df["math"].mean(), 2))
print("Average physics grade:", round(df["physics"].mean(), 2), "\n")

print("--- Best  student ---")
df["total"] = df["math"] + df["physics"]
best_student = df.sort_values(by="total", ascending=False).head(1)
print(best_student[["name", "math", "physics", "total"]])
print("--- 3. Top 3 students ---")
best_3_student = df.sort_values(by=["total", "name"], ascending=[False, True]).head(3)

print(best_3_student[["name", "math", "physics", "total"]])
