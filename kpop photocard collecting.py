print("Welcome to the Kpop Photo Card Collecting Program!")

collector_name = input("Enter your name: ")

photo_cards = []

print("\nEnter details for Kpop Photo Card:")
member_name = input("Member Name: ")
group_name = input("Group Name: ")
year = int(input("Release Year: "))
condition = input("Condition (Mint, Good, Poor): ")

photo_cards.append({
    "Member Name": member_name,
    "Group Name": group_name,
    "Release Year": year,
    "Condition": condition
})

print("\nCollected Kpop Photo Cards:")

for i, card in enumerate(photo_cards, start=1):
    print(f"\nKpop Photo Card {i} Details:")
    for key, value in card.items():
        print(f"{key}: {value}")

print(f"\nThank you, {collector_name}! Happy Kpop Photo Card Collecting!")

