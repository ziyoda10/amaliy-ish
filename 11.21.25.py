1.
# class Composer:
#     count = 0
#     def __init__(self,name,dob,country):
#         self.name=name
#         self.dob=dob
#         self.country=country
#         Composer.count += 1


# print(Composer.count)  

# c1 = Composer("yoldoshboyeva ziyoda", 2010, "uzbekistan")
# print(Composer.count)  

# c2 = Composer("hande erchel", 1998, "turkey")
# c3 = Composer("peter parker", 1962, "france")
# print(Composer.count) 

2.
# def salom(**names_dict):
#     print(names_dict)

# salom( name="ali",age=24)

3.
def int_to_str(integer):
    return str(integer)

def str_to_int(string):
    return int(string)
print(int_to_str(1))
print(str_to_int("10"))    
print(int_to_str(2313))  

4.
# def find_pet(items, pet_name):
#     formatted = pet_name.capitalize()
#     keys_as_text = "|".join(items.keys())

#     if keys_as_text.find(pet_name) != -1:
#         return f"{formatted} is gone..."
#     else:
#         return f"{formatted} shu yerda!"
    

# pet_name = "timmy"

# items1 = {"tv": 30, "timmy": 20, "stereo": 50}
# print(find_pet(items1, pet_name)) 

# items2 = {"tv": 30, "stereo": 50}
# print(find_pet(items2, pet_name))

# items3 = {}
# print(find_pet(items3, pet_name)) 

# 5.
# def reverse_words(text):
#     words = text[::-1]
#     return " ".join(words)

# print(reverse_words("ziyoda"))
# print(reverse_words("mirxon"))

6.
def to_scottish_screaming(text):

    soz = str.maketrans({v: "E" for v in "aeiouAEIOU"})
    

    return text.translate(soz).upper()

print(to_scottish_screaming("hello world"))

print(to_scottish_screaming("Mr. Fox was very naughty"))

print(to_scottish_screaming("Butterflies are beautiful!"))
7.
def vowels(word):
    unli = "aeiouAEIOU"
    count = 0
    for char in word:
        if char in unli:
            count += 1
    return count


def consonants(word):
    unli = "aeiouAEIOU"
    count = 0
    for char in word:
        
        if char.isalpha() and char not in unli:
            count += 1
    return count

print(vowels('Jameel SAEB'))         
print(consonants('He|\o mY Fr*end'))  
print(consonants("Smithsonian"))      
print(vowels("Smithsonian"))          





