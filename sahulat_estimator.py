import csv
import os

SERVICES_FILE = "services.csv"
BOOKINGS_FILE = "bookings_output.csv"

def load_services():
    """Reads all services and their PKR price ranges from services.csv."""
    services = {}
    if not os.path.exists(SERVICES_FILE):
        print(f"Error: '{SERVICES_FILE}' not found! Please place it in the same folder.")
        return services

    try:
        with open(SERVICES_FILE, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                s_id = row["service_id"].strip().upper()
                services[s_id] = {
                    "category": row["category"].strip(),
                    "name": row["service_name"].strip(),
                    "min_price": float(row["min_price_pkr"]),
                    "max_price": float(row["max_price_pkr"])
                }
    except (IOError, KeyError, ValueError) as e:
        print(f"Error reading '{SERVICES_FILE}': {e}")
    return services

def load_bookings():
    """Loads existing bookings from bookings_output.csv."""
    bookings = []
    if not os.path.exists(BOOKINGS_FILE):
        return bookings

    try:
        with open(BOOKINGS_FILE, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                bookings.append(row)
    except IOError as e:
        print(f"Warning: Could not read '{BOOKINGS_FILE}': {e}")
    return bookings

def save_bookings(bookings):
    """Saves all bookings to bookings_output.csv."""
    fieldnames = [
        "booking_id", "customer_name", "service_id", "service_name",
        "min_price_pkr", "max_price_pkr", "estimated_avg_pkr",
        "late_cancel_fee_pkr", "status"
    ]
    try:
        with open(BOOKINGS_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(bookings)
    except IOError as e:
        print(f"Error saving bookings: {e}")

def add_booking(services, bookings):
    """Creates a new booking using services.csv price ranges."""
    if not services:
        print("Cannot add booking because services list is empty.")
        return

    print("\n--- Available Sahulat Services ---")
    for s_id, info in services.items():
        print(f"  {s_id} | {info['category']} - {info['name']} "
              f"(Range: Rs. {info['min_price']:.0f} - Rs. {info['max_price']:.0f})")

    customer = input("\nEnter customer name: ").strip()
    if not customer:
        print("Error: Customer name cannot be empty.")
        return

    s_id = input("Enter Service ID (e.g., S001): ").strip().upper()
    if s_id not in services:
        print("Error: Invalid Service ID. Please choose from the list above.")
        return

    service = services[s_id]
    min_p = service["min_price"]
    max_p = service["max_price"]
    avg_cost = round((min_p + max_p) / 2, 2)
    # 20% late cancellation fee based on estimated average cost
    cancel_fee = round(avg_cost * 0.20, 2)

    booking = {
        "booking_id": str(len(bookings) + 1),
        "customer_name": customer,
        "service_id": s_id,
        "service_name": service["name"],
        "min_price_pkr": f"{min_p:.0f}",
        "max_price_pkr": f"{max_p:.0f}",
        "estimated_avg_pkr": f"{avg_cost:.0f}",
        "late_cancel_fee_pkr": f"{cancel_fee:.0f}",
        "status": "Confirmed"
    }

    bookings.append(booking)
    save_bookings(bookings)

    print(f"\nSuccess! Booking Confirmed (ID: {booking['booking_id']})")
    print(f"Service: {service['name']} ({service['category']})")
    print(f"Price Range: Rs. {min_p:.0f} - Rs. {max_p:.0f}")
    print(f"Estimated Average Cost: Rs. {avg_cost:.0f}")
    print(f"Late Cancellation Fee (20%): Rs. {cancel_fee:.0f}")

def view_bookings(bookings):
    """Displays all saved bookings from CSV."""
    print("\n--- Saved Sahulat Bookings ---")
    if not bookings:
        print("No bookings found.")
        return

    for b in bookings:
        print(f"ID: {b['booking_id']} | {b['customer_name']} | {b['service_name']} ({b['service_id']}) | "
              f"Range: Rs. {b['min_price_pkr']}-{b['max_price_pkr']} | "
              f"Est: Rs. {b['estimated_avg_pkr']} | Cancel Fee: Rs. {b['late_cancel_fee_pkr']} | [{b['status']}]")

def cancel_booking(bookings):
    """Cancels an existing booking and updates bookings_output.csv."""
    view_bookings(bookings)
    if not bookings:
        return

    b_id = input("\nEnter Booking ID to cancel: ").strip()
    if not b_id.isdigit():
        print("Error: Booking ID must be a valid number.")
        return

    for b in bookings:
        if b["booking_id"] == b_id:
            if b["status"] == "Cancelled":
                print("Notice: This booking is already cancelled.")
                return
            b["status"] = "Cancelled"
            save_bookings(bookings)
            print(f"Success: Booking ID {b_id} cancelled. Late Cancellation Fee: Rs. {b['late_cancel_fee_pkr']}")
            return

    print("Error: No booking found with that ID.")

def main():
    services = load_services()
    bookings = load_bookings()

    while True:
        print("\n==========================================")
        print("   SAHULAT BOOKING COST ESTIMATOR (CSV)")
        print("==========================================")
        print("1. New Booking & Price Range Estimate")
        print("2. View All Bookings")
        print("3. Cancel Booking (Check Late Fee)")
        print("4. Exit")

        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            add_booking(services, bookings)
        elif choice == "2":
            view_bookings(bookings)
        elif choice == "3":
            cancel_booking(bookings)
        elif choice == "4":
            print("Thank you for using Sahulat. Goodbye!")
            break
        else:
            print("Error: Invalid option. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()