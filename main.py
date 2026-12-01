import time
valid_coin = False 
valid_weight = False


values = {
    "£2 Coin bag": {
        "bag value (£)": 20.00,
        "weight of one coin (g)": 12.00,
        "total weight (g)": 120.00
    },
    "£1 Coin bag": {
        "bag value (£)": 20.00,
        "weight of one coin (g)": 8.75,
        "total weight (g)": 175.00
    },
    "£0.50 Coin bag": {
        "bag value (£)": 10.00,
        "weight of one coin (g)": 8.00,
        "total weight (g)": 160.00
    },
    "£0.20 Coin bag": {
        "bag value (£)": 10.00,
        "weight of one coin (g)": 5.00,
        "total weight (g)": 250.00
    },
    "£0.10 Coin bag": {
        "bag value (£)": 5.00,
        "weight of one coin (g)": 6.50,
        "total weight (g)": 325.00
    },
    "£0.05 Coin bag": {
        "bag value (£)": 5.00,
        "weight of one coin (g)": 3.25,
        "total weight (g)": 325.00
    },
    "£0.02 Coin bag": {
        "bag value (£)": 1.00,
        "weight of one coin (g)": 7.12,
        "total weight (g)": 356.00
    },
    "£0.01 Coin bag": {
        "bag value (£)": 1.00,
        "weight of one coin (g)": 3.56,
        "total weight (g)": 356.00
    }
}



with open("CoinCount.txt", "r") as STORAGE_TXT:
    PRINT_STORED = STORAGE_TXT.read()

names = []

for line in PRINT_STORED.splitlines():
    parts = line.split(" - ")

    name = parts[0]
    coin_type = parts[1]
    weight_of_bag = parts[2]
    result = parts[3]

    names.append((name, coin_type, weight_of_bag, result))

names.sort()
number = 1



time.sleep(0.25)
print()
print("1 - Add a new data")
print("2 - Show table")
print("3 - Remove data")
print("4 - Show statistics")
print()
time.sleep(0.50)

user_input = input("Please select your chosen option: ")
print()

if user_input == "1":
    time.sleep(0.25)
    print()
    name_input = input("Please enter your name: ").upper().strip()
    print()
    while (not valid_coin):
        coin_input = input("Please enter your coin type: £")
        print()
        if f"£{coin_input} Coin bag" in values:
            print("Valid coin type!")
            valid_coin = True
        else:
            print("Invalid coin type!")
            print()
            valid_coin = False 

    print()
    while (not valid_weight) :
            weight_input_int = int(input(f"Please enter weight of the bag (make sure the weight is a multiple of {single_weight}) : "))  # makes it so users can only input numbers(int) for weight 
            weight_input = str(weight_input_int)  # converts the weight from a int to a str so it can be written into the txt file
            while not (weight_input_int % single_weight):
                print(f"Error weight input is not a multiple of {single_weight}")
            print()

            correct_weight = values[f"£{coin_input} Coin bag"]["total weight (g)"]

            single_weight = values[f"£{coin_input} Coin bag"]["weight of one coin (g)"]

            if weight_input_int == values[f"£{coin_input} Coin bag"]["total weight (g)"]:
                print("Correct weight!")
                print()
                valid_weight = True 
                weight_validation = "CORRECT"

            else:
                weight_validation = "INCORRECT"
                print("Incorrect weight!")
                print()
                valid_weight = True
                time.sleep(0.75)

                missing_weight = correct_weight - weight_input_int 

                missing_coins = round(missing_weight / single_weight) # should work out how many coins a user needs to input
                                                                      # e.g a user puts 108 grams for the £2 bag they are missing one £2 coin
                                                                      # Currently does not work, gives user how many £ they are missing not the ammount of coins

                if missing_weight > 0:
                    print(f"You are missing {missing_weight} grams!. Bag should be equal to {correct_weight}")
                    print()
                    print(f"You are missing {missing_coins} coin")
                
                elif missing_weight < 0:
                    print(f"You are over by {abs(missing_weight)} grams! Bag should be equal to {correct_weight}")
                    print()
                    print(f"You are over by {abs(missing_coins)}")

    with open("CoinCount.txt", "a") as STORAGE_TXT:
        STORAGE_TXT.write(name_input + " - " + coin_input + " - " + weight_input + " - " + weight_validation + "\n")

elif user_input == "2":
    print(f"| {'No.':<4} | {'Name':<18} | {'Coin Type':<12} | {'Weight of Bag (g)':<20} | {'Result':<20} |")
    print("-" * 90)

    for name, coin_type, weight_of_bag, result in names:
        print(f"| {number:<4} | {name:<18} | {'£' + str(coin_type):<12} | {str(weight_of_bag) + ' grams':<20} | {result:<20} |")
        number += 1

elif user_input == "3":
    print(f"| {'No.':<4} | {'Name':<18} | {'Coin Type':<12} | {'Weight of Bag (g)':<20} | {'Result':<20} |")
    print("-" * 90)
    
    for name, coin_type, weight_of_bag, result in names:
        print(f"| {number:<4} | {name:<18} | {'£' + str(coin_type):<12} | {str(weight_of_bag) + ' grams':<20} | {result:<20} |")
        number += 1

    print()
    num_selection = int(input("Enter the number of the data to remove: "))
    remove_data = names[num_selection -1]
    names.remove(remove_data)

    with open("CoinCount.txt", "w") as STORAGE_TXT:
        for name, coin_type, weight_of_bag, result in names:
            STORAGE_TXT.write(f"{name} - {coin_type} - {weight_of_bag} - {result}\n")

    print("Data successfully removed!")
    print()


elif user_input == "4":
    # This will show the number of bags each inputted user has done and % correct
    unique_names = []

    print(f"| {'No.':<4} | {'Name':<18} | {'Total bags':<12} | {'Correct bags':<20} | {'Incorrect bags':<20} | {'Accuracy (%)':<20} |")
    print("-" * 113)
    
    for name, coin_type, weight_of_bag, result in names:
        if name not in unique_names:
            unique_names.append(name)

    for person_name in unique_names:
        bags_counted = 0
        correct_bags = 0
        incorrect_bags = 0

        for name, coin_type, weight_of_bag, result in names:
            if person_name == name:
                bags_counted +=1

                if result == "CORRECT":
                    correct_bags +=1

                else:
                    incorrect_bags +=1    

        accuracy = (correct_bags / bags_counted) * 100

        print(f"| {number:<4} | {person_name:<18} | {bags_counted:<12} | {correct_bags:<20} | {incorrect_bags:<20} | {round(accuracy):<20} |")
        number += 1