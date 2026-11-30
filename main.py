import time
valid_coin = False 
valid_weight = False
valid_user_input = False 
valid_name_input = False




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

    names.append((name, coin_type, weight_of_bag))

names.sort()
number = 1


time.sleep(0.25)
print()
print("1 - Add a new data")
print("2 - Show table")
print("3 - Remove data")
print()
time.sleep(0.50)

while (not valid_user_input):

    user_input = input("Please select your chosen option: ")
    print()

    if user_input == "1":
        valid_user_input = True
        time.sleep(0.25)
        print()
        while (not valid_name_input):
            name_input = input("Please enter your name: ")
            print()
            if not name_input.isalpha():
                valid_name_input = False
                print("Please only enter alphabetical characters")
                print()
            else:
                valid_name_input = True

        while (not valid_coin):
            coin_input = input("Please enter your coin type: £")
            print()
            if f"£{coin_input} Coin bag" in values:
                print("Valid coin type!")
                single_weight = values[f"£{coin_input} Coin bag"]["weight of one coin (g)"]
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
                print("Error weight input is not a multiple of 12")
            print()

            correct_weight = values[f"£{coin_input} Coin bag"]["total weight (g)"]

            single_weight = values[f"£{coin_input} Coin bag"]["weight of one coin (g)"]

            if weight_input_int == values[f"£{coin_input} Coin bag"]["total weight (g)"]:
                print("Correct weight!")
                print()
                valid_weight = True 

            else:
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
            STORAGE_TXT.write(name_input + " - " + coin_input + " - " + weight_input + "\n")

    elif user_input == "2":
        valid_user_input = True 
        print(f"| {'No.':<4} | {'Name':<18} | {'Coin Type':<12} | {'Weight of Bag (g)':<20} |")
        print("-" * 69)

        for name, coin_type, weight_of_bag in names:
            print(f"| {number:<4} | {name:<18} | {'£' + str(coin_type):<12} | {str(weight_of_bag) + ' grams':<20} |")
            number += 1

    elif user_input == "3":
        valid_user_input = True 
        print(f"| {'No.':<4} | {'Name':<18} | {'Coin Type':<12} | {'Weight of Bag (g)':<20} |")
        print("-" * 69)
    
        for name, coin_type, weight_of_bag in names:
            print(f"| {number:<4} | {name:<18} | {'£' + str(coin_type):<12} | {str(weight_of_bag) + ' grams':<20} |")
            number += 1

        print()
        num_selection = int(input("Enter the number of the data to remove: "))
        remove_data = names[num_selection -1]
        names.remove(remove_data)

        with open("CoinCount.txt", "w") as STORAGE_TXT:
            for name, coin_type, weight_of_bag in names:
                STORAGE_TXT.write(f"{name} - {coin_type} - {weight_of_bag}\n")
                print("Data successfully removed!")
                print()
    else:
        valid_user_input = False
        print("That is not a valid option! Please try again.")
        print()
