name = input("Please enter your name: ")
def introduction():
    print("Welcome to the Decision Maker!")
    print("This program will help you make decisions based on your input.")
    print(f"Hello, {name}! Let's get started.")
    age = int(input(f"So {name}: how old are you? "))
    if age >= 18:
        print(f"Okay {name}, you are an adult.")
    else:
        print(f"Dang {name}, you are a minor. Lol")

def grade_calculator():
    print(f"Okay {name}, Let's calculate your grade.")
    score = int(input("Please enter your score (0-100): "))
    if score >= 90 and score <= 100:
        print(f"Okay {name}, your grade is A.")
    elif score >= 80 and score <= 89:
        print(f"Okay {name}, your grade is B.")
    elif score >= 70 and score <= 79:
        print(f"Okay {name}, your grade is C.")
    elif score >= 60 and score <= 69:
        print(f"Okay {name}, your grade is D.")
    else:
        print(f"Unfortunately {name}, your grade is F. Better luck next time!")
    
def make_decision():
    print(f"Okay {name}, What decision do you need help with?")
    print("1. Career")
    print("2. Education")
    print("3. Personal Life")
    choice = int(input("Please enter the number corresponding to your choice: "))
    
    if choice == 1:
        print(f"Okay {name}, you chose Career. Consider your skills, interests, and job market trends.")
    elif choice == 2:
        print(f"Okay {name}, you chose Education. Think about your goals, learning style, and available resources.")
    elif choice == 3:
        print(f"Okay {name}, you chose Personal Life. Reflect on your values, relationships, and well-being.")
    else:
        print("Invalid choice. Please try again.")
        
introduction()
grade_calculator()
make_decision()