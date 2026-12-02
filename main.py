from datetime import date

from models.trip import Trip
from models.destination import Destination
from models.expense import Expense
from models.transport import Transport
from models.travel_category import TravelCategory


print("================================")
print("   TRIPWISE TRAVEL SYSTEM")
print("================================")


# Taking Trip Details from User

print("\nENTER TRIP DETAILS")

trip_id = int(input("Enter Trip ID: "))
city = input("Enter Destination City: ")
start_date = date.fromisoformat(input("Enter Start Date (YYYY-MM-DD): "))
end_date = date.fromisoformat(input("Enter End Date (YYYY-MM-DD): "))

transport_mode = input("Enter Transport Mode: ")
category_name = input("Enter Travel Category: ")


# Creating Trip Object

trip1 = Trip(
    trip_id,
    city,
    start_date,
    end_date,
    transport_mode,
    category_name
)


# Creating Destination Object

destination1 = Destination(
    1,
    city,
    input("Enter Country: "),
    input("Enter Destination Description: ")
)


# Creating Transport Object

transport1 = Transport(
    1,
    transport_mode,
    input("Enter Transport Provider: "),
    float(input("Enter Transport Cost: "))
)


# Creating Travel Category Object

category1 = TravelCategory(
    1,
    category_name,
    input("Enter Category Description: ")
)


# Creating Expense Object

print("\nENTER EXPENSE DETAILS")

expense1 = Expense(
    int(input("Enter Expense ID: ")),
    trip_id,
    input("Enter Expense Category: "),
    float(input("Enter Expense Amount: ")),
    date.fromisoformat(input("Enter Expense Date (YYYY-MM-DD): ")),
    input("Enter Expense Description: ")
)


# Displaying All Details

print("\n================================")
print("       TRIPWISE REPORT")
print("================================")

print("\nTRIP DETAILS")
print(trip1)

print("\nDESTINATION DETAILS")
print(destination1)

print("\nTRANSPORT DETAILS")
print(transport1)

print("\nTRAVEL CATEGORY")
print(category1)

print("\nEXPENSE DETAILS")
print(expense1)


# Mutability Demonstration

print("\n===== MUTABILITY =====")

expense1.amount = 6000.0

print("Updated Expense:")
print(expense1)


# Immutability Demonstration

print("\n===== IMMUTABILITY =====")

try:
    destination1.city = "Mumbai"

except Exception as e:
    print("Destination cannot be changed!")
    print("Error:", e)


print("\n===== DEMO COMPLETED =====")