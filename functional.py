
kvadrat = lambda x: x ** 2
kub = lambda x: x ** 3
ildiz = lambda x: x ** 0.5

for i in range(1, 6):
    print(f"Son: {i}")
    print(f"  Kvadrati: {kvadrat(i)}")
    print(f"  Kubi: {kub(i)}")
    print(f"  Ildizi: {ildiz(i):.2f}")
    print("-" * 20)




words = ["python", "djAnGo", "API", "developer"]


lowercase_words = list(map(lambda w: w.lower(), words))
print("Kichik harflarda:", lowercase_words)

capitalized_words = list(map(lambda w: w.capitalize(), lowercase_words))
print("Bosh harf bilan:", capitalized_words)

