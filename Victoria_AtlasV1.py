print("Welcome to Victoria Atlas!")

# 1. Cleaner Database (Keys match titles dynamically)
lore_db = {
    "luxottica": {"title": "Luxottica", "category": "Region"},
    "nocturnia": {"title": "Nocturnia", "category": "Region"},
    "dawnscathe": {"title": "Dawnscathe", "category": "Region"},
    "valcara": {"title": "Valcara", "category": "Region"}
}

# Fill placeholders dynamically to avoid massive visual clutter while developing
fields = [
    "overview", "history", "light_spectrum", "geography_climate", 
    "key_locations", "inhabitants", "culture", "agriculture", 
    "specializations", "government_politics", "economy_industry", 
    "education", "military", "philosophy", "beliefs", 
    "rumors_legends", "trivia"
]
for region in lore_db.values():
    for field in fields:
        region.setdefault(field, ".")


# 2. FIXED DUPLICATION: Single function to display a lore entry
def print_lore_entry(entry):
    print(f"\n=== {entry['title'].upper()} ({entry['category']}) ===")
    # Loop over fields to replace 38 individual print statements with 3 lines
    for key, value in entry.items():
        if key not in ["title", "category"]:
            # Formats 'light_spectrum' into 'Light Spectrum' dynamically
            label = key.replace("_", " ").title()
            print(f"{label}: {value}")


def show_menu():
    print("\n=== Victoria Atlas ===")
    print("1. Regions Overview")
    print("2. Search")
    print("3. Exit")


# 3. DYNAMIC MENU: Region choices generated directly from your database keys
def explore_menu():
    print("\n=== Explore Regions ===")
    for index, key in enumerate(lore_db.keys(), 1):
        print(f"{index}. {lore_db[key]['title']}")
    print(f"{len(lore_db) + 1}. Return to Main Menu")


def search_lore():
    print("\n=== LORE SEARCH BAR ===")
    query = input("Enter character, location, or item: ").strip().lower()

    matches = [entry for key, entry in lore_db.items() 
               if query in key or query in entry["title"].lower()]

    if matches:
        for entry in matches:
            print_lore_entry(entry)
    else:
        print("No lore entries found for that topic.")


# 4. STREAMLINED GAME LOOP: No redundant nested validation
show_menu()
while True:
    choice = input("Please pick an option (1-3): ").strip()

    if choice == "1":
        regions_list = list(lore_db.keys())
        exit_option = len(regions_list) + 1
        
        while True:
            explore_menu()
            region_choice = input(f"Please pick a region (1-{exit_option}): ").strip()

            if region_choice.isdigit():
                rc_int = int(region_choice)
                
                # Dynamic selection: Handles any number of regions seamlessly
                if 1 <= rc_int <= len(regions_list):
                    selected_region = regions_list[rc_int - 1]
                    print_lore_entry(lore_db[selected_region])
                    
                    back_choice = input("\nWould you like to go back to the regions menu? (y/n): ").strip().lower()
                    if back_choice == "y":
                        continue
                    break  # Breaks out to return to main menu
                    
                elif rc_int == exit_option:
                    break
                    
            print(f"Invalid choice! Please type a number from 1 to {exit_option}.")
        
        print("\nReturning to main menu...")
        show_menu()

    elif choice == "2":
        search_lore()
        show_menu()

    elif choice == "3":
        print("Victoria will miss you!")
        break
    else:
        print("Invalid option. Please choose 1, 2, or 3.")