w1=input("enter words").split()
longest=w1[0]
for word in w1:
	if len(word)>len(longest):
		longest=word
print(longest)
print(len(longest))

