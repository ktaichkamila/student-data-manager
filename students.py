import csv,json
from pathlib import Path

file = Path("data/students.csv")
file_json = Path("data/students.json")
file_txt = Path("data/summary.txt")

rows = [
    ["id","fullname","score"],
    [1,"John Doe",50.50],
    [2,"Chloe Dan",90.00],
    [3,"Daizy Taylor",82.30],
    [4,"Emily Good",70.00],
    [5,"Sila Smith",66.70]
]
sum_score = 0
nb_of_students = 0
avg =0 
with file.open("w",newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

with file.open("r") as f:
    reader = csv.DictReader(f)
    data = []
    top_student = ""
    top_score = 0
    for row in reader:
        print(row["id"],row["fullname"],row["score"])
        records = {"id":row["id"],"name":row["fullname"],"score":row["score"],"result":0.00}
        data.append(records)
        if top_score < float(row["score"]):
            top_score = float(row["score"])
            top_student = row["fullname"]
        sum_score += float(row["score"])
        nb_of_students +=1
    avg = sum_score / nb_of_students
    data[0]["result"]= avg
    print("The calculated average for the class is", avg)
    file_json.write_text(json.dumps(data,indent=4))  
    loaded = json.loads(file_json.read_text())
    print(loaded)
    with file_txt.open("w") as txt:
            txt.write(f"Students count:{nb_of_students}\n Top student: {top_student} \n Top score: {top_score}\n Average: {avg}")

    content = file_txt.read_text()
    print(content)







