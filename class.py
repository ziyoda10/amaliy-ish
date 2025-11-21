# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def compare_age(self,other):
#         if self.age < other.age:
#             return f"{other.name} mendan katta"
#         elif self.age > other.age:
#             return f"{other,name} mendan kichkina"
#         else:
#             return f"{other.name}bilan teng"
        
# p1 = Person("bobur",15)
# p2 = Person("ziyoda",15)
# p3 = Person("miron",14)

# print(p1.compare_age(p1))
# print(p1.compare_age(p2))
# print(p1.compare_age(p3))


class Canculator:
    def __init__(self,number):
      self.number = number
    #   self.subtract = subtract
    #   self.multiply = multiply

    def canculator_py(self,other):
        if self.number + other:
            return f"{other}sonni qoshish"
        elif self.number - other:
            return f"{other}sonni ayirish"
        elif self.number * other:
            return f"{other}sonni kopaytirish"
        else:
            return f"{other.add}amalarn bajar"
        

#add(a, b) — qo‘shish
#subtract(a, b) — ayirish
#multiply(a, b) — ko‘paytirish
#divide(a, b) — bo‘lish

obj = Canculator(10)
obj = Canculator(35)
obj = Canculator(45)

print(obj.canculator_py(5))
print(obj.canculator_py(15))
print(obj.canculator_py(45))


class BankAccount:
    def __init__(self):
        self.__balans = 0  

    def depozit(self, miqdor):
        if miqdor > 0:
            self.__balans += miqdor
        else:
            print("Miqdor musbat bo‘lishi kerak.")

    def yechib_ol(self, miqdor):
        if miqdor <= 0:
            print("Miqdor musbat bo‘lishi kerak.")
        elif miqdor > self.__balans:
            print("Balansda yetarli mablag‘ mavjud emas.")
        else:
            self.__balans -= miqdor

    def balansni_ko_rsat(self):
        return self.__balans



hisob = BankAccount()
hisob.depozit(200)
hisob.yechib_ol(50)
print(hisob.balansni_ko_rsat())  







        