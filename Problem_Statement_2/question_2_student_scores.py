import requests
import matplotlib.pyplot as plt

API_URL = "https://dummyjson.com/c/f53e-0f3d-4b41-8446"

response = requests.get(API_URL, timeout=15)

if response.status_code == 200:
    data = response.json()
    students = data.get("students", [])

    names = []
    scores = []
    for student in students:
        name = student.get("name")
        score = student.get("score")

        names.append(name)
        scores.append(score)

        print(f"Name: {name}, Score: {score}")
    if scores:
        average = sum(scores) / len(scores)
        print("Average Score:", average)
    else:
        print("No student scores available.")

else:
    print("Failed to fetch data")

plt.bar(names, scores)

plt.xlabel("Students")
plt.ylabel("Test Scores")
plt.title("Student Test Scores")

plt.show()