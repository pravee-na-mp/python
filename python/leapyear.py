StartYear=int(input("enter the start your:"))
print("enter the last year")
endYear=int(input("enter the end you"))
print("list of leap year")
for year in range(StartYear,endYear):
	if((year%4==0)and(year%100!=0)or(year%400==0)):
		print(year)
	

