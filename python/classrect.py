class rect:
	def __init__(self,l,b):
		self.l=l
		self.b=b
	def area(self):
		return self.l*self.b
	def perimeter(self):
		return 2*(self.l+self.b)
		
r1=rect(10,5)
r2=rect(8,6)

print("rectangle 1")
print("area", r1.area())
print("perimeter", r1.perimeter())

print("rectangle 2")
print("area", r2.area())
print("perimeter", r2.perimeter())

if r1.area() > r2.area():
	print("rectangle 1 greater area ")
elif r1.area() < r2.area():
	print("rectangle 2 greater area ")
else:
	print("both are equal")
