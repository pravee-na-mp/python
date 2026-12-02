class pub:
	def __init__(self, name):
		self.name=name

class book(pub):
	def __init__(self, name, title, author):
		super().__init__(name)
		self.title=title
		self.author=author
		
class python(book):
	def __init__(self, name, title, author, price, pages):
		super().__init__(name, title, author)
		self.price=price
		self.pages=pages
	
	def display(self):
		print(self.name)
		print(self.title)
		print(self.author)
		print(self.price)
		print(self.pages)
p=python("windows", "autobiography of praveena", "Ms.praveena", 999, 200)
p.display()

