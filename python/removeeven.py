n=[1,2,3,4,5,6,7]
for i in n[:]:
	if i%2==0:
		n.remove(i)		
print(n)
