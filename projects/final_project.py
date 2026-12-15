# MM, 1st period Programming I, 4th of July Sleepover

# ------->>> ALT+Z HIGHLY RECCOMENDED <<<-------

# - - - - - - - - - - - Information <~

player_stats = {
    "Health": 100,
    "Intelligence": 10,
    "Stealth": 10, #      v sleep deprivation is -2 so that it is set to 0 on the first turn.
    "Sleep Deprivation": -2 # <----- I don't know how to run time in the background. add + ~2 at end of every turn instead.
}

abilities = []
ability_stats = {
    "Fat Daddy's Margherita Pizza (Heal)": [20, 0, 0, 0, 0, 0, 8],
    "Cohen's Laptop": [0, 3, 0, 0, 0, -1, 2],
    "Red Snappers": [0, 0, 0, 0, -1, 0, 2],
    "Seven Layer Dip": [5, 0, 4, 0, 0, 0, 2],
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
    "Cohen's Backyard": [0, 1, 2, 6, 7, 10],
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

descriptions = ["You're in the girls room. The room is dark and humid with pipes running through the ceiling above you. Mirai sleeps on the bed and you're set up on the floor. ", "You're in the basement, the boy's room. You can tell that a bunch of teenagers occupy this room. The air carries the harsh stench of feet.", "Cohen's dining room has a very long dining table, enough to fit the entire friend group and everybody who's no longer actively with you. The size of the table makes you uncomfortable.", "Cohen's backyard is very nicely set up. There are flowers that you didn't know could live here thriving in his garden. You can really tell that his dad is a landscaper.", "Cohen's living room is full of… things… They're cool things, but you can't really describe them. There's a large television in front of you, not currently on.", "You're on The Deck. You can hear a familiar song playing from the Block Party.", "At the Parking Garage, you've said something embarrassing and none of your team is reassuring you about it. The moon is just barely rising over the mountains, and you're filled with determination", "You don't like the name of this establishment, but you and your friends have gotten a plethora of garlic twist coupons for it. You, however, are not interested in the garlic twists, but the delicious margherita pizza. You take several pizzas and hide them under your shirt.", "You hear kids screaming and crying out here, and right next to each other are a huge swimming pool with murky water and a towering foam machine that rains unknown foamy substances.", "In the center of the road is a large cannon-like thing that says 'CANDY' in a scary font on the side. You really hope that it isn't loaded with jolly ranchers or tootsiepops.", "People without kids are crowding around the food tables out here. There are those who are bringing food out to the tables, those who are taking food from the table, and somebody telling people that they can't eat the food"]

interactables = {
    "Talk to Mirai": "\tMirai: Have you gone out yet? They have cake! Or something. You can go out through Cohen's backyard.",
    "Cohen's Laptop": "Cohen's sleeping with his laptop resting on his chest, which is still playing Death Note. You don't want to wake him.",
    "Open Refrigerator": "There's the seven layer dip that somebody brought. It seems… kind of old… You're worried that one of the Knudsens will notice if you take it.",
    "Check Box of.... Something?": "Oh, it's the little paper explosives that Leo brought, although... they don't seem too little. Cohen's siblings seem to be eyeballing them.",
    "Talk to Leo & Isaac C.": '\tIsaac: "Do you want to watch Skinamarink?"\n\tLeo: "Nooo! Way too scary!"\n\tIsaac: "Do you want to watch... Ouija?"\n\tLeo: "No. Not scary enough."\n\tIsaac: "Mirai said we should watch Heathers-"\n\tLeo: "NO!!! They`re all CHOPPED!!',
    "Check on Cohen's Little Brother": "You don't know which one this is, but you hope he's not the one who lended you his room...",
    "Look at the view.": "It's beautiful. Health restored and sleep deprivation set to 0.",
    "Ponder Brody": "Didn't he work at Los Hermanos?",
    "Follow trail of hair...": "You follow the trail of hair, only to discover two familiar (and yet disturbingly unfamiliar) faces. Finley and Harrison from your middle school are out here shaving everybody's heads! They offer you $25 to get a buzzcut.",
    "Laser Man...": "He ignores you. It's not laser time yet!",
    "Talk to Lost Kid": "Some kid who got lost. Apparently his friends left him for garlic twists while he was getting cotton candy."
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

# nevermind that doesn't work apparently!!! ugh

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
            item_choice = u_abilities[item_choice]
            u_stats["Health"] += a_stats[item_choice][0]
            u_stats["Intelligence"] += a_stats[item_choice][1]
            u_stats["Stealth"] += a_stats[item_choice][2]
            u_stats["Sleep Deprivation"] += a_stats[item_choice][3]
            opp_stats[opponent][0] += a_stats[item_choice][4]
            opp_stats[opponent][1] += a_stats[item_choice][5]

            for stat in a_stats[item_choice]:
                if stat and a_stats[item_choice].index(stat) <= 3:
                    print(f"Something feels different about your {list(u_stats.keys())[a_stats[item_choice].index(stat)]}")
                elif a_stats[item_choice].index(stat) == 4:
                    print(f"{item_choice} did {stat} damage to {opponent}!")
                elif a_stats[item_choice].index(stat) > 4:
                    break
                else:
                    continue

            if a_stats[item_choice][-1] == 0:
                return
            else:
                a_stats[item_choice][-1] -= 1
                if a_stats[item_choice][-1] == 0:
                    u_abilities.remove(item_choice)
            return item_choice
        elif not u_abilities:
            print("\nYou actually don't have any abilities. Lock in!\n")
            input("[enter]")
            continue
        else:
            print("How did you get here?")
            continue

def enemy_turn(opponent, weapon, u_stats=player_stats, opp_stats=enemy_stats):
    """The player's turn for combat."""
    print(f"\n{opponent}'s turn!\n{opponent} did {opp_stats[opponent][1]} damage with {weapon}")
    u_stats["Health"] -= opp_stats[opponent][1]
    print(f"Your Health: {u_stats["Health"]}")
    return u_stats["Health"]

def travelling(travel=place_travel, list=place_list, location=player_location):
    """Code for travelling between locations."""
    print(f"\nCurrent Location: {location}\nYou could go to:")
    for place in travel[location]:
        print(f"\t[{place}] {list[place]}")
    while True:
        try:
            choice = int(input("Pick: "))
        except:
            print("Not an option.")
            continue
        else:
            if choice not in travel[location] or len(str(choice)) == 0:
                print("Not an option.")
                continue
        return list[choice]
    

print("\nYou  wake up in a cold sweat. There's a faint light in front of you, but otherwise you find that the room you're in is hardly lit. You don't remember what happened.\n'Hey! You're awake!' you spin around to see the comforting face of Mirai. 'The Block Party is all set up now. There should be food out there! You should go get a plate, it's uh... it's edible, I guess.'")
print("With every turn you take, you feel your energy getting weaker...\n")
while True:
    player_stats["Sleep Deprivation"] += 2
    print(descriptions[place_list.index(player_location)])
    print(f"\nWould you like to:\n\t[1] Move\n\t[2] {interact_keys[place_list.index(player_location)]}\n\t[3] Inventory")
    while True:
        try:
            action = int(input("Pick: "))
        except:
            print("Not an option.")
        else:
            break
    if action == 1:
        player_location_check = travelling(place_travel, place_list, player_location)
        if not events["F&H"] and place_list.index(player_location_check) == 7:
            print("You don't really want to go right now, it's pretty expensive...")
            input("[enter]")
            continue
        elif player_stats["Stealth"] < 14 and place_list.index(player_location_check) == 6:
            print("You don't want to risk being seen by somebody and look suspicious. If only you were a little stealthier...")
            input("[enter]")
            continue
        elif place_list.index(player_location_check) == 7 and events["F&H"]:

            if "Fat Daddy's Margherita Pizza (Heal)" not in abilities:
                abilities.append("Fat Daddy's Margherita Pizza (Heal)")
            else:
                ability_stats["Fat Daddy's Margherita Pizza (Heal)"][-1] = 8

            interactables["Talk to Mirai"] = "\tMirai:...That pizza wasn't very filling. Do you think anybdoy at the Block Party knows where to get some REALLY yummy food?"
            player_location = player_location_check
            print(f"\nYou're now in {player_location}!")
            continue
        else:
            player_location = player_location_check
            print(f"\nYou're now in {player_location}!")
            continue

    elif action == 2:
        interaction = interact_keys[place_list.index(player_location)]
        print(interactables[interact_keys[place_list.index(player_location)]])
        input("[enter]")

        if interaction == "Cohen's Laptop" and events["CLB"]:
            print("You take Cohen's Laptop.")
            abilities.append("Cohen's Laptop")
            events["Laptop"] = True
            interactables["Cohen's Laptop"] = "It's not there anymore... You took it... remember?"
            continue

        elif interaction == "Open Refrigerator" and not events["7layer"] and not events["Laptop"] and events["CLB"]:
            print("You take the seven layer dip and share it with Elijah.\n\tElijah joins your team!")
            abilities.append("Seven Layer Dip")
            abilities.append("Elijah (limited attack)")
            events["7layer"] = True
            continue

        elif interaction == "Check Box of.... Something?" and events["Heathers"]:
            if "Red Snappers" not in abilities:
                print("You take a couple of red snappers. They're fun to play with.")
                abilities.append("Red Snappers")
            else:
                print("You already have some.")
            continue

        elif interaction == "Talk to Leo & Isaac C." and not events["Heathers"]:
            print("You're confronted by Leo!\n\tLeo: Grr... I don't want to watch Heathers!")
            while enemy_stats["Leo"][0] >= 1:
                if not player_stats["Health"] >= 1:
                    lose = False
                    break
                player_turn("Leo")
                if not enemy_stats["Leo"][0] >= 1:
                    break
                elif player_stats["Health"] < 1:
                    lose = False
                    break
                input("[enter]")
                lose = enemy_turn("Leo", "his indecision!")
                input("[enter]")
                if not lose:
                    print("You've failed! Failure!")
                    break
                else:
                    continue
            if lose:
                print("Victory! You got Leo to sit down and watch Heathers.\n\tIsaac C. joins your team!")
                abilities.append("Isaac C. (limited attack)")
                events["Heathers"] = True
                interactables["Talk to Leo & Isaac C."] = "\tLeo: I'm sorry... We should have watched Skinamarink..."
                input("[enter]")
                continue
            else:
                print("Defeat. Better luck next time.")
                break

        elif interaction == "Check on Cohen's Little Brother" and not events["CLB"]:
            print("You're confronted by Cohen'ss little brother!\n\tYou have no idea which one this is...")
            while enemy_stats["Cohen's Little Brother"][0] >= 1:
                if not player_stats["Health"] >= 1:
                    lose = False
                    break
                snap = player_turn("Cohen's Little Brother", player_stats, abilities, ability_stats, enemy_stats)
                if snap == "Red Snappers":
                    print("He seems really excited by the little explosives you gave him.")
                    break
                if not enemy_stats["Cohen's Little Brother"][0] >= 1:
                    break
                elif not player_stats["Health"] >= 1:
                    lose = False
                    break
                input("[enter]")
                lose = enemy_turn("Cohen's Little Brother", "his weird bird vocabulary!")
                input("[enter]")
                if not lose:
                    print("You've failed! Failure!")
                    break
                else:
                    continue
            if lose:
                print("Victory! You've defeated Cohen's Little Brother.")
                events["CLB"] = True
                interactables["Check on Cohen's Little Brother"] = "You don't know where he's gone."
                interactables["Cohen's Laptop"] = "It seems like Cohen has gone off somewhere..."
                input("[enter]")
                continue
            else:
                print("Defeat. Better luck next time.")
                break
        
        elif interaction == "Look at the view.":
            player_stats["Sleep Deprivation"] = 0
            player_stats["Health"] = 100

        elif interaction == "Follow trail of hair..." and not events["F&H"]:
            print("You are confronted by Finley and Harrison!\n\tYou don't even recognize Harrison... or Finley, for that matter (he's missing a lot of hair).")
            while enemy_stats["Finley & Harrison"][0] >= 1:
                if not player_stats["Health"] >= 1:
                    lose = False
                    break
                player_turn("Finley & Harrison")
                if not enemy_stats["Finley & Harrison"][0] >= 1:
                    break
                elif not player_stats["Health"] >= 1:
                    lose = False
                    break
                input("[enter]")
                lose = enemy_turn("Finley & Harrison", "their wild hair cutting!")
                input("[enter]")
                if not lose:
                    print("You've failed! Failure!")
                    break
                else:
                    continue
            if lose:
                print("Victory! You've shooed away your old pals.\n\tThey dropped a bunch of coupons for garlic twists at Fat Daddy's!")
                events["F&H"] = True
                interactables["Follow trail of hair..."] = "Knowing where this came from, you don't really want to be anywhere near it."
                interactables["Talk to Mirai"] = "\tMirai: I'm getting kind of hungry... how about you?"
                print(f"\tMirai: Yay! Free garlic twists! We should head over to Fat Daddy's sometime, huh? It's just through Cohen's backyard.")
                input("[enter]")
                continue
            else:
                print("Defeat. Better luck next time.")
                break

        elif interaction == "Laser Man..." and events["TBG"] is True and events["F&H"] is True:
            print("Are you ready?")
            input("[enter]")
            while enemy_stats["Laser Man"][0] >= 1:
                if not player_stats["Health"] >= 1:
                    lose = False
                    break
                player_turn("Laser Man")
                if not enemy_stats["Laser Man"][0] >= 1:
                    break
                elif not player_stats["Health"] >= 1:
                    lose = False
                    break
                input("[enter]")
                lose = enemy_turn("Laser Man", "his laser motorcycle!")
                input("[enter]")
                if not lose:
                    print("You've failed! Failure!")
                    break
                else:
                    continue
            if lose:
                print("Victory! You've survived the block party.\n\tThere's a strange ringng in your ears... and you open your eyes just to realize that the whole ordeal was a dream.\n\tThe ringing is your phone. You pick it up.\n\tIt's all of your friends, asking you why you're so late to the sleepover!")
                print("Congrats!")
                break
            else:
                print("Defeat. Better luck next time.")
                break
        elif interaction == "Talk to Lost Kid" and events["F&H"] and not events["TBG"]:
            print("You are confronted by The Bad Group (the Provo Friends)!\n\tLeo's vague posting about their crimes, so you don't entirely get why they're so bad.\n\tEverybody is confused.")
            input("[enter]")
            while enemy_stats["The Bad Group"][0] >= 1:
                if not player_stats["Health"] >= 1:
                    lose = False
                    break
                player_turn("The Bad Group")
                if not enemy_stats["The Bad Group"][0] >= 1:
                    break
                elif not player_stats["Health"] >= 1:
                    lose = False
                    break
                input("[enter]")
                lose = enemy_turn("The Bad Group", "their unfamiliar inside jokes!")
                input("[enter]")
                if not lose:
                    print("You've failed! Failure!")
                    break
                else:
                    continue
            if lose:
                print("Victory! You've fended off against the Provo Friends!\n\tLeo joins your team!")
                abilities.append("Leo (limited attack)")
                events["TBG"] = True
                input("[enter]")
            else:
                print("Defeat. Better luck next time.")
                break

        elif interaction == "Talk to Mirai" and events["7layer"]:
            print("You are confronted by Mirai!\n\tShe can't believe that you ate the seven layer dip without her...")
            input("[enter]")
            while enemy_stats["Mirai"][0] >= 1:
                if not player_stats["Health"] >= 1:
                    lose = False
                    break
                player_turn("Mirai")
                if not enemy_stats["Mirai"][0] >= 1:
                    break
                elif not player_stats["Health"] >= 1:
                    lose = False
                    break
                input("[enter]")
                lose = enemy_turn("Mirai", "her masterful taekwondo skills!")
                input("[enter]")
                if not lose:
                    print("You've failed! Failure!")
                    break
                else:
                    continue
            if lose:
                print("Victory! You've successfully apologized to Mirai for not sharing the dip!\n\tMirai joins your team!")
                abilities.append("Mirai (limited attack)")
                events["Hsiao"] = True
                input("[enter]")
            else:
                print("Defeat. Better luck next time.")
                break

    elif action == 3:
        if abilities:
            print("You currently have:")
            for ability in abilities:
                print(f"\t[{abilities.index(ability)}] {ability}")
            print("What would you like to use? (Leave blank or fill with something invalid to skip.)")
            while True:
                try:
                    use = int(input("Here:"))
                except:
                    break
                else:

                    if use > len(abilities):
                        break
                    use = abilities[use]
                    player_stats["Health"] += ability_stats[use][0]
                    player_stats["Intelligence"] += ability_stats[use][1]
                    player_stats["Stealth"] += ability_stats[use][2]
                    player_stats["Sleep Deprivation"] += ability_stats[use][3]

                    for stat in ability_stats[use]:
                        if stat and ability_stats[use].index(stat) <= 3:
                            print(f"Something feels different about your {list(player_stats.keys())[ability_stats[use].index(stat)]}")
                        else:
                            continue

                    if ability_stats[use][-1] == 0:
                        break
                    else:
                        ability_stats[use][-1] -= 1
                        if ability_stats[use][-1] == 0:
                            abilities.remove(use)
                break

        else:
            print("It's empty.")
            input("[enter]")
    if events["TBG"] and events["F&H"]:
        interactables["Laser Man..."] = "You hear a motorcycle revving up."