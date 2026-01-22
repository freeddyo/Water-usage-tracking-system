water_usage_records = []

def record_usage():
    date = input("Enter date: ")
    litres = float(input("Enter water usage (litres): "))
    water_usage_records.append({
        "date": date,
        "litres": litres
    })
    print("Water usage recorded")

def view_usage():
    if not water_usage_records:
        print("No usage records found")
    else:
        for w in water_usage_records:
            print("Date:", w["date"], "| Litres Used:", w["litres"])

def main():
    while True:
        print("1. Record Water Usage")
        print("2. View Usage Records")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            record_usage()
        elif choice == "2":
            view_usage()
        elif choice == "3":
            break
        else:
            print("Invalid choice")

main()
