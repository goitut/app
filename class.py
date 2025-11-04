# from typing import Self
# # class Car:
# #   def __init__(self, brand: str, horsepower: int) -> None:
# #     self.brand = brand
# #     self.horsepower = horsepower

# #   def drive(self) -> None:
# #     print(f'{self.brand} is driving!')

# #   def get_info(self) -> None:
# #     print(f'{self.brand} with {self.horsepower} horsepower')



# #  whar are dunder methods?

# class Car:
#   def __init__(self, brand: str, horsepower: int) -> None:
#     self.brand = brand
#     self.horsepower = horsepower
#   def __str__(self) -> str:
#     return f'{self.brand}, {self.horsepower}hp'
  
#   def __add__(self, other: Self) -> str:
#     return f'{self.brand} & {other.brand}'

# volvo: Car = Car('volvo', 200)
# bmw: Car = Car('BMW', 240)
# print(volvo + bmw)

class Student:
  count = 0
  total_gpa = 0

  def __init__(self, name, gpa):
    self.name = name
    self.gpa = gpa
    Student.count += 1
    Student.total_gpa += gpa

  def get_info(self):
    return f'{self.name} {self.gpa}'
  
  @classmethod
  def get_count(cls):
    return f'Total # of students: {cls.count}'
  
  @classmethod
  def get_average_gpa(cls):
    if cls.count == 0:
      return 0
    else:
      return f'Average gpa{cls.total_gpa / cls.count: .2f}'
  

student1 = Student('Spongebob', 3.2)
student1 = Student('Patrick', 2.0)
student1 = Student('Spongebob', 4.0)


print(Student.get_count())
print(Student.get_average_gpa())