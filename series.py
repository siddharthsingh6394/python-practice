import pandas as pd

# Series
marks = pd.Series([50, 20, 30, 60, 70, 55])
print(marks)

# DataFrame
data = {
    'sn': [1, 2, 3],
    'name': ["Sidd", "Krish", "Bnadhan"],
    'city': ["Unnao", "Baliya", "Unnao"],
    'course': ["CSE", "AIML", "IT"],
    'marks': [50, 20, 30]
}

df = pd.DataFrame(data)

print(df)

print(df['city'][2])
print(df['name'][2])

# Count students from Unnao
c = 0

for i in range(len(df)):
    if df["city"][i] == "Unnao":
        c += 1

print("Students from Unnao:", c)

# Students data
stu = {
    'name': ["Sidd", "Krish", "Bnadhan"],
    'city': ["Unnao", "Baliya", "Unnao"],
    'Roll no.': [2, 4, 6],
    'marks': [50, 20, 30]
}

stu = pd.DataFrame(stu)

# Save CSV
stu.to_csv("rr.csv", index=False)
print("CSV created successfully")

# Read CSV
data = pd.read_csv("rr.csv")
print(data)

# Add 2 to marks
print(data["marks"] + 2)

# Average marks
def avg():
    total = 0

    for i in range(len(stu)):
        total += stu["marks"][i]

    print("Average marks:", total / len(stu))

avg()

# Print students from Unnao
def loc():
    for i in range(len(stu)):
        if stu["city"][i] == "Unnao":
            print(stu["name"][i])

loc()