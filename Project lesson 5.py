pokemon = {
    "name": "Pikachu",
    "type": "Electric",
    "hp": 35
}

while True:
    action = input("What would you like to do? (view, lookup, edit, add, quit): ").lower()

    if action == "view":
        print(pokemon)

    elif action == "lookup":
        stat = input("What stat do you want to see? > ").lower()
        value = pokemon.get(stat)
        if value is not None:
            print(f"{pokemon['name']}'s {stat} is {value}")
        else:
            print("Stat not found.")

    elif action == "edit":
        stat = input("What stat do you want to edit? > ").lower()
        if stat in pokemon:
            new_value = input(f"What is the new value for {stat}? > ")

            # ubah ke angka jika hp
            if stat == "hp":
                new_value = int(new_value)

            pokemon[stat] = new_value
            print(f"{stat} has been updated to {new_value}.")
        else:
            print("Stat not found.")

    elif action == "add":
        stat = input("What stat do you want to add? > ").lower()
        value = input(f"What is the value for {stat}? > ")

        if stat == "hp":
            value = int(value)

        pokemon[stat] = value
        print(f"{stat} has been added.")

    elif action == "quit":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
