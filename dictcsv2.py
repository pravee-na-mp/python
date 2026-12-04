import csv
data=[
	{"ID":1, "name" : "Anu", "salary": 200000},
	{"ID":2, "name" : "Ram", "salary": 250000},
	]
with open("employee.csv", "w", newline="") as file:
	writer=csv.DictWriter(file, fieldnames=["ID","name", "salary"])
	writer.writeheader()
	writer.writerows(data)
	
with open("employee.csv", "r") as file:
	reader=csv.reader(file)
	for row in reader:
		print(row)
