# MM, 1st period Programming I, 4th of July Sleepover

# ------->>> ALT+Z HIGHLY RECCOMENDED <<<-------

# - - - - - - - - - - - Information <~

player_stats = {
    "Health": 100,
    "Intelligence": 10,
    "Stealth": 10,
    "Sleep Deprivation": 0 # <----- I don't know how to run time in the background. add + ~2 at end of every turn instead.
}

abilities = []
ability_stats = {
    "Fat Daddy's Margherita Pizza (Heal)": [20, 0, 0, 0, 0, 8],
    "Cohen's Laptop": [0, 3, 0, 0, 0, -1, 1],
    "Red Snappers": [0, 0, 0, 0, -1, 0, 1],
    "Seven Layer Dip": [5, 0, 4, 0, 0, 0, 1],
    "Mirai (limited attack)": [0, 0, 0, 0, -19, -2, 3],
    "Leo (limited attack)": [5, 0, 0, -10, -5, 0, 3],
    "Isaac C. (limited attack)": [0, 0, 0, -10, -13, 0, 3],
    "Elijah (limited attack)": [0, 0, 0, 5, -17, -1, 3]
}
enemy_stats = {
    "Cohen's Little Brother": [20, 15],
    "Finley & Harrison": [35, 10],
    "Leo": [40, 17],
    "Laser Man": [42, 20],
    "Mirai": [38, 19],
    "The Bad Group": [35, 12]
}
place_travel = {
    "Basement (Girls Room)": [1, 3],
    "Basement (Boys Room)": [0, 2, 3],
    "Cohen's Dining Room": [1, 3, 4, 5],
    "Cohen's Backyard": [0, 1, 2, 6, 7],
    "Cohen's Living Room": [2, 5],
    "The Deck": [2, 4],
    "Parking Garage": [3],
    "Fat Daddy's": [3],
    "Block Party: Foam Machine of Death and Swimming Pool of Disease": [9],
    "Block Party: Laser Man's Candy Cannon": [8, 10],
    "Block Party: The Part Outside Cohen's House with Tons of Food that You Aren't Allowed to Eat According to Somebody but You Don't Remember Who Even Said That": [2, 3, 4, 8, 9]
}
place_list = list(place_travel.keys()) # easier access to the keys IMO
player_location = place_list[0]

descriptions = ["You're in the girls room. The room is dark and moist with pipes running through the ceiling above you. Mirai sleeps on the bed and you're set up on the floor. ", "You're in the basement, the boy's room. You can tell that a bunch of teenagers occupy this room. The air carries the harsh stench of feet.", "Cohen's dining room has a very long dining table, enough to fit the entire friend group and everybody who's no longer actively with you. The size of the table makes you uncomfortable.", "Cohen's backyard is very nicely set up. There are flowers that you didn't know could live here thriving in his garden. You can really tell that his dad is a landscaper.", "Cohen's living room is full of… things… They're cool things, but you can't really describe them. There's a large television in front of you, not currently on.", "You're on The Deck. You can hear a familiar song playing from the Block Party.", "At the Parking Garage, you've said something embarrassing and none of your team is reassuring you about it. The moon is just barely rising over the mountains, and you're filled with determination", "You don't like the name of this establishment, but you and your friends have gotten a plethora of garlic twist coupons for it. You, however, are not interested in the garlic twists, but the delicious margherita pizza. You take several pizzas and hide them under your shirt.", "You hear kids screaming and crying out here, and right next to each other are a huge swimming pool with murky water and a towering foam machine that rains unknown foamy substances.", "In the center of the road is a large cannon-like thing that says 'CANDY' in a scary font on the side. You really hope that it isn't loaded with jolly ranchers or tootsiepops.", "People without kids are crowding around the food tables out here. There are those who are bringing food out to the tables, those who are taking food from the table, and somebody telling people that they can't eat the food"]

interactables = {
    "Talk to Mirai": "Have you gone out yet? They have cake! Or something.",
    "Cohen's Laptop": "Cohen's sleeping with his laptop resting on his chest, which is still playing Death Note. You don't want to wake him.",
    "Open Refrigerator": "There's the seven layer dip that somebody brought. It seems… kind of old… You're worried that one of the Knudsens will notice if you take it.",
    "Box of... Something?": "Oh, it's the little paper explosives that Leo brought, although... they don't seem too little. Cohen's siblings seem to be eyeballing them.",
    "Leo & Isaac C.": '\tIsaac: "Do you want to watch Skinamarink?"\n\tLeo: "Nooo! Way too scary!"\n\tIsaac: "Do you want to watch... Ouija?"\n\tLeo: "No. Not scary enough."\n\tIsaac: "Mirai said we should watch Heathers-"\n\tLeo: "NO!!! They`re all CHOPPED!!',
    "Cohen's Little Brother": "You don't know which one this is, but you hope he's not the one who lended you his room...",
    "The view.": "It's beautiful. Sleep deprivation set to 0.",
    "Brody": "I thought you workd at Los Hermanos?",
    "Trail of hair...": "You follow the trail of hair, only to discover two familiar (and yet disturbingly unfamiliar) faces. Finley and Harrison from your middle school are out here buzzing everybody's heads! They offer you $25 to get a buzz.",
    "Laser Man...": "He ignores you. It's not laser time yet!",
    "Lost Kid": "Some kid who got lost. Apparently his friends left him for garlic twists while he was getting cotton candy."
}
interact_keys = list(interactables.keys())

events = {
    "F&H": False,
    "Laptop": False,
    "CLB": False,
    "Heathers": False,
    "TBG": False,
    "7layer": False,
    "Hsiao": False,
    "Fin.": False
}

# - - - - - - - - - - - Functions <~
#   functions are down here because I don't want to type in every single parameter every single time i call them...
def player_turn(opponent, u_stats=player_stats, u_abilities=abilities, a_stats=ability_stats, opp_stats=enemy_stats):
    """The player's turn for combat."""
    item_choice = 0
    while True:
        print(f"{opponent} Health: {opp_stats[opponent][0]}")
        print(f"Your Healh: {u_stats["Health"]}\n")
        while True:
            try:
                print("What will you do:\n\t[1] Talk\n\t[2] Ability")
                u_action = int(input("Pick: "))
            except:
                print("Not an option.\n")
            else:
                break

        if u_action == 1: # Talk               
                    # vvvvv I want it to break if the opponent's name is wrong...
            opp_stats[opponent][0] -= u_stats["Intelligence"]
            print(f"\nYou talked to {opponent}! You did {u_stats["Intelligence"]} damage!\n{opponent} health: {opp_stats[opponent][0]}\n")
            return
        
        elif u_action == 2 and u_abilities: # Ability

            print("What will you choose:")
            for ability in u_abilities:
                print(f"\t[{u_abilities.index(ability)}] {ability}")

            while True:
                try:
                    item_choice = int(input("Here: "))
                except:
                    print("Not an option.")
                else:
                    break

            u_stats["Health"] += a_stats[item_choice][0]
            u_stats["Intelligence"] += a_stats[item_choice][1]
            u_stats["Stealth"] += a_stats[item_choice][2]
            u_stats["Sleep Deprivation"] += a_stats[item_choice][3]
            opp_stats[opponent][0] += a_stats[item_choice][4]
            opp_stats[opponent][1] += a_stats[item_choice][5]

            if a_stats[item_choice][0]:
                print("Something feels different about your Health...")
            elif a_stats[item_choice][1]:
                print("Something feels different about your Intelligence...")
            elif a_stats[item_choice][2]:
                print("Something feels different about your Stealth...")
            elif a_stats[item_choice][3]:
                print("Something feels different about your sleepiness...")
            elif a_stats[item_choice][4]:
                print(f"{item_choice} did {-1 * a_stats[item_choice][4]} damage to {opponent}!")
                # >>> YOU'RE HERE <<<





            if a_stats[item_choice][-1] == 0:
                return
            else:
                a_stats[item_choice][-1] -= 1
                if a_stats[item_choice][-1] == 0:
                    a_stats[item_choice].pop()
            return
        elif not u_abilities:
            print("\nYou actually don't have any abilities. Lock in!\n")
            continue
        else:
            print("How did you get here?")
            continue
    return

def enemy_turn(opponent, weapon, u_stats=player_stats, opp_stats=enemy_stats):
    print(f"\n{opponent}'s turn!\n{opponent} did {opp_stats[opponent][1]} damage with {weapon}")
    u_stats["Health"] -= opp_stats[opponent][1]
    print(f"Your Health: {u_stats["Health"]}")
    return
    

print("\nYou  wake up in a cold sweat. There's a faint light in front of you, but otherwise you find that the room you're in is hardly lit. You don't remember what happened.\n'Hey! You're awake!' you spin around to see the comforting face of Mirai. 'The Block Party is all set up now. There should be food out there! You should go get a plate, it's uh... it's edible, I guess.'")
while True:
    print(descriptions[place_list.index(player_location)])
    print(f"\nWould you like to:\n\t[1] Move\n\t[2] {interact_keys[place_list.index(player_location)]}\n\t[3] Inventory")
    action = input("Pick: ")
    player_turn("Leo")
    enemy_turn("Leo", "his indecision!")
    break