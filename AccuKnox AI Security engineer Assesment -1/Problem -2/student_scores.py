import requests
import matplotlib.pyplot as plt
url = "http://127.0.0.1:5000/students"
response = requests.get(url, timeout=10)
response.raise_for_status()
students = response.json()
names = []
scores = []

for student in students:
    names.append(student["name"])
    scores.append(student["score"])

average = sum(scores) / len(scores)
print("Student Scores:")
for i in range(len(names)):
    print(names[i], ":", scores[i])
print("\nAverage Score:", average)
plt.bar(names, scores)
plt.xlabel("Student Names")
plt.ylabel("Test Scores")
plt.title("Student Test Scores")
plt.axhline(
    average,
    linestyle="--",
    label="Average Score"
)

plt.legend()
plt.tight_layout()
plt.show()