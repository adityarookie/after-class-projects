celsius = int(input("What is the temperature in celsuis near you "))
outfit =""
apli = ["yes","ok","y","true"]

if celsius < 28:
    outfit = "raincoat"
    print("it is a slight cold day today")
    print(f"wear a {outfit}")
else:
    outfit = "casuals"
    print("It is a normal day today")
    print(f"wear {outfit}")

answers = input("Are there puddles, when you walk on the road? (yes/no)").strip().lower()
puddles = answers in apli

if puddles == "yes" or "true" or "y" or "ok":
    outfit = "Boots"
    print("There seems to be alot of water")
    print(f"wear {outfit}")
elif answers not in apli:
    print("Have a nice day in the warmth")


