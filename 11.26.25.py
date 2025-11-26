def sum_odd_and_even(numbers):
    even_sum = 0 
    odd_sum = 0  

    for num in numbers:
        if num % 2 == 0:     
            even_sum += num
        else:                 
            odd_sum += num

    return [even_sum, odd_sum]
print(sum_odd_and_even([1, 2, 3, 4, 5, 6]))      
print(sum_odd_and_even([-1, -2, -3, -4, -5, -6])) 
print(sum_odd_and_even([0, 0])) 


def top_note(student):
    name = student["name"]                
    top = max(student["notes"])           

    return {
        "name": name,
        "top_note": top
    }

print(top_note({ "name": "ziyoda", "notes": [3, 5, 4] }))

print(top_note({ "name": "bobur", "notes": [1, 4, 6] }))


print(top_note({ "name": "amirxon", "notes": [1, 2, 3] }))


def format_date(date_str):
    month, day, year = date_str.split("/")
    

    return year + day + month

print(format_date("11/12/2019")) 
print(format_date("12/31/2019"))  
print(format_date("01/15/2019")) 

"Salom"




"Ali"
