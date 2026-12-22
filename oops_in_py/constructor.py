class student:

  def __init__(self,name,standard,marks,year):
    self.name = name
    self.standard = standard 
    self.marks = marks 
    self.year = year 
 
  def get_info(self):
      print(f"the student name is {self.name} and student is in {self.standard} and the score is {self.marks} in {self.year}") 

s1= student("bhanu",12,455,2025)
s1.get_info()


class ngo:
   def __init__(self,name,fund,year):
      self.name = name
      self.fund = fund 
      self.year = year 
   def info(self):
      print(f"This NGO name is {self.name} and have a fund of {self.fund} $ and it is started in year {self.year}")
   def worker(self):
      print(f"{self.name} workes here ")

employ1 = ngo("NARI SAKTI ",500000,2024)
employ1.info()
employ1.worker()

