import random
from wordlists import countries, animals, foods, objects, flowers, drinks, colors

def random_word_picker():
    # Map category names to lists
    categories = {
        "countries": countries,
        "animals": animals,
        "foods": foods,
        "objects": objects,
        "flowers": flowers,
        "colors": colors,
        "drinks": drinks,
    }

    category_list = list(categories.keys())

    print("Welcome to the Random Word Picker!")
    print("Choose a category by number")
    print("\nType 'all' for all categories.")
    print("Type 'quit' to exit.\n")

    # Display numbered categories
    for i, cat in enumerate(category_list, start=1):
        print(f"{i}. {cat}")
    print()

    choice = input("Your choice: ").strip().lower()

    if choice == "quit":
        print("Goodbye!")
        return None

    if choice == "all":
        all_words = [word for words in categories.values() for word in words]
        return random.choice(all_words)

    if choice.isdigit():
        num = int(choice)
        if 1 <= num <= len(category_list):
            cat_name = category_list[num - 1]
            return random.choice(categories[cat_name])
        else:
            print("Invalid number. Please try again.")
            return None

    if choice in categories:
        return random.choice(categories[choice])

    print("Invalid choice. Please try again.")
    return None