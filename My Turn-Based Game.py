import random

# Initialize player and PC stats
player_hp = 100
pc_hp = 100

opponent_viewing = input("Press V to view opponent list: ").lower()
if opponent_viewing == "v":
    print("""
1 - Adam
2 - Sean
3 - Kevin
    """)
    opponent_list = input("Select an opponent by pressing either 1, 2, or 3: ")
    opponents = {
        "1": "Adam",
        "2": "Sean",
        "3": "Kevin"
    }


    def opponent_selection(opponent_list):
        output = ""
        for opponent in opponent_list:
            output = opponents.get(opponent, "Stranger")
            break  # to ensure the first typed value is the one selected in case of a typo
        return output


    opponent_name = opponent_selection(opponent_list)


    def print_status():
        print(f"Your HP: {player_hp} | {opponent_name}'s HP: {pc_hp}\n")


    def player_attack():
        damage = random.randint(10, 30)
        return damage


    def pc_attack():
        damage = random.randint(10, 30)
        return damage


    def player_defend(damage):
        return damage * 0.5


    def pc_defend(damage):
        return damage * 0.5


    def game_turn():
        global player_hp, pc_hp
        print("Press 'x' to attack or 'z' to defend:")
        player_input = input().lower()
        pc_choice = random.choice(['attack', 'defend'])
        while player_hp and pc_hp >= 0:
            if player_input == 'x':  # Attack
                if pc_choice == 'attack':  # Attack
                    damage = player_attack()
                    pc_hp -= damage
                    print(f"You attacked {opponent_name} for {damage} damage!")
                    if pc_hp < 0:
                        pc_hp = 0
                        break
                    # Opponent's Attack:
                    elif player_hp and pc_hp > 0:
                        damage = pc_attack()
                        player_hp -= damage
                        print(f"{opponent_name} attacked you for {damage} damage!")
                        if player_hp < 0:
                            player_hp = 0
                        break
                    else:
                        break
                else:  # Defend
                    damage = player_attack()
                    reduced_player_damage = pc_defend(damage)
                    pc_hp -= reduced_player_damage
                    print(f"You attacked {opponent_name} for {damage} damage, but {opponent_name} blocked, so you delivered {reduced_player_damage} damage!")
                    if pc_hp < 0:
                        pc_hp = 0
                    break

            elif player_input == 'z':  # Defend
                if pc_choice == 'attack':  # Attack
                    damage = pc_attack()
                    reduced_pc_damage = player_defend(damage)
                    player_hp -= reduced_pc_damage
                    print(f"{opponent_name} attacked you for {damage} damage, but you blocked it, so you received {reduced_pc_damage} damage!")
                    if player_hp < 0:
                        player_hp = 0
                    break

                else:  # Defend
                    print(f"You and {opponent_name} both defended!")
                    break
            else:
                print("Invalid input. You must press 'x' to attack or 'z' to defend.")
                break

        print_status()

    def main():
        global player_hp, pc_hp
        print(f""" 
Welcome to the Text Battle Game!
You and your opponent '{opponent_name}' both start with 100 hit points.
The one who goes down to 0 hit points first loses.
Let's begin...\n
""")
        while True:
            game_turn()
            if player_hp <= 0 < pc_hp:
                print(f"Game Over! {opponent_name} wins!")
                break
            elif pc_hp <= 0 < player_hp:
                print("You win!")
                break


    if __name__ == "__main__":
        main()

else:
    print("Invalid input!")
