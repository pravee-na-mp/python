class bank:
	def __init__(self,acno,name,actype,bal):
		self.acno=acno
		self.name=name
		self.actype=actype
		self.bal=bal
	def deposite(self,am):
		self.bal=self.bal+am
		print("deposited")
	def withdraw(self,am):
		if am <= self.bal:
			self.bal=self.bal-am
			print("withdrawal done")
		else:
			print("insufficient ")
		
	def display(self):
		print("account number",self.acno)
		print("account name",self.name)
		print("account type",self.actype)
		print("account balance",self.bal)
		
b1=bank(101,"praveena","savings",5000)
b1.display()
b1.deposite(2000)
print("balance after deposite",b1.bal)
b1.withdraw(1500)
print("balance after deposite",b1.bal)
