import random


MAX_STAT = 10
MIN_STAT = 0
DAYS_TO_WIN = 10


def clamp_stat(value):
    """Keeps each stat between 0 and 10."""
    if value < MIN_STAT:
        return MIN_STAT
    if value > MAX_STAT:
        return MAX_STAT
    return value


def create_pet():
    print("====================================")
    print("           MY VIRTUAL PET")
    print("====================================")
    name = input("What do you want to name your pet? ").strip()

    if name == "":
        name = "Pixel"

    return {
        "name": name,
        "hunger": random.randint(2, 5),
        "energy": random.randint(5, 9),
        "happiness": random.randint(4, 8),
        "cleanliness": random.randint(5, 9),
        "health": random.randint(7, 10),
        "day": 1,
        "coins": random.randint(2, 5),
    }


def stat_bar(value):
    filled = "#" * value
    empty = "-" * (MAX_STAT - value)
    return f"[{filled}{empty}] {value}/10"


def get_mood(pet):
    if pet["health"] <= 2:
        return "sick"
    if pet["hunger"] >= 8:
        return "very hungry"
    if pet["energy"] <= 2:
        return "very tired"
    if pet["cleanliness"] <= 2:
        return "very dirty"
    if pet["happiness"] >= 8:
        return "very happy"
    return "calm"


def pet_drawing(mood):
    faces = {
        "sick": "(x_x)",
        "very hungry": "(o_o)",
        "very tired": "(-_-)",
        "very dirty": "(>_<)",
        "very happy": "(^_^)",
        "calm": "(._.)",
    }
    face = faces.get(mood, "(._.)")
    return [
        " /\\_/\\",
        f"( {face} )",
        " > ^ <",
    ]


def show_pet(pet):
    mood = get_mood(pet)
    print()
    print("---------- STATUS ----------")
    for line in pet_drawing(mood):
        print(line)
    print(f"Name: {pet['name']}")
    print(f"Day: {pet['day']}")
    print(f"Mood: {mood}")
    print(f"Hunger:      {stat_bar(pet['hunger'])}")
    print(f"Energy:      {stat_bar(pet['energy'])}")
    print(f"Happiness:   {stat_bar(pet['happiness'])}")
    print(f"Cleanliness: {stat_bar(pet['cleanliness'])}")
    print(f"Health:      {stat_bar(pet['health'])}")
    print(f"Coins: {pet['coins']}")
    print("----------------------------")


def update_stats(pet, hunger=0, energy=0, happiness=0, cleanliness=0, health=0, coins=0):
    pet["hunger"] = clamp_stat(pet["hunger"] + hunger)
    pet["energy"] = clamp_stat(pet["energy"] + energy)
    pet["happiness"] = clamp_stat(pet["happiness"] + happiness)
    pet["cleanliness"] = clamp_stat(pet["cleanliness"] + cleanliness)
    pet["health"] = clamp_stat(pet["health"] + health)
    pet["coins"] = max(0, pet["coins"] + coins)


def feed_pet(pet):
    if pet["coins"] <= 0:
        print(f"You do not have coins to buy food for {pet['name']}.")
        return False

    print(f"{pet['name']} ate its favorite food.")
    update_stats(pet, hunger=-4, energy=1, happiness=1, coins=-1)
    return True


def play_with_pet(pet):
    if pet["energy"] <= 1:
        print(f"{pet['name']} is too tired to play.")
        update_stats(pet, happiness=-1)
        return False

    games = ["catch the ball", "treasure hunt", "jumping obstacles"]
    game = random.choice(games)
    earned_coins = random.randint(1, 3)

    print(f"You played {game} with {pet['name']}.")
    print(f"You earned {earned_coins} coins.")
    update_stats(
        pet,
        hunger=2,
        energy=-3,
        happiness=3,
        cleanliness=-2,
        coins=earned_coins,
    )
    return True


def let_pet_sleep(pet):
    print(f"{pet['name']} took a refreshing nap.")
    update_stats(pet, hunger=2, energy=4, happiness=1, cleanliness=-1, health=1)
    return True


def bathe_pet(pet):
    print(f"You bathed {pet['name']}. Now your pet looks shiny.")
    update_stats(pet, energy=-1, happiness=1, cleanliness=5, health=1)
    return True


def visit_vet(pet):
    if pet["coins"] < 2:
        print("You need 2 coins to visit the vet.")
        return False

    print(f"The vet took care of {pet['name']}.")
    update_stats(pet, health=4, happiness=1, coins=-2)
    return True


def next_day(pet):
    pet["day"] += 1
    update_stats(pet, hunger=1, energy=-1, happiness=-1, cleanliness=-1)

    if pet["hunger"] >= 8:
        update_stats(pet, health=-1)
    if pet["cleanliness"] <= 2:
        update_stats(pet, health=-1)
    if pet["happiness"] <= 2:
        update_stats(pet, health=-1)


def random_event(pet):
    number = random.randint(1, 5)

    if number == 1:
        print(f"Surprise: {pet['name']} found a coin under the couch.")
        update_stats(pet, coins=1)
    elif number == 2:
        print(f"Oops: {pet['name']} stepped in a puddle and got dirty.")
        update_stats(pet, cleanliness=-2)
    elif number == 3:
        print(f"Sweet moment: {pet['name']} gave you a hug.")
        update_stats(pet, happiness=1)


def check_ending(pet):
    if pet["health"] <= 0:
        print()
        print(f"{pet['name']} got too sick and needs to rest for several days.")
        print("Game over. Try again and take better care of your pet.")
        return True

    if pet["day"] > DAYS_TO_WIN:
        print()
        print("====================================")
        print("              YOU WIN")
        print("====================================")
        print(f"{pet['name']} lived {DAYS_TO_WIN} days with you.")
        print(f"Final mood: {get_mood(pet)}")
        print(f"Final coins: {pet['coins']}")
        return True

    return False


def show_menu():
    print()
    print("What do you want to do?")
    print("1. Feed")
    print("2. Play")
    print("3. Sleep")
    print("4. Bathe")
    print("5. Visit the vet")
    print("6. Check status")
    print("7. Exit")


def handle_choice(pet, choice):
    if choice == "1":
        return feed_pet(pet)
    if choice == "2":
        return play_with_pet(pet)
    if choice == "3":
        return let_pet_sleep(pet)
    if choice == "4":
        return bathe_pet(pet)
    if choice == "5":
        return visit_vet(pet)
    if choice == "6":
        print("You checked your pet's status.")
        return False
    if choice == "7":
        print(f"Thanks for taking care of {pet['name']}.")
        return "exit"

    print("Invalid option. Try again.")
    return False


def play_virtual_pet():
    pet = create_pet()
    game_over = False

    while not game_over:
        show_pet(pet)
        show_menu()
        choice = input("Choose an option: ").strip()
        action_result = handle_choice(pet, choice)

        if action_result == "exit":
            game_over = True
        elif action_result:
            next_day(pet)
            random_event(pet)
            game_over = check_ending(pet)


if __name__ == "__main__":
    play_virtual_pet()
