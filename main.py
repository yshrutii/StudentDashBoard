
from datetime import date
from dataclasses import dataclass
import json
import csv
from pathlib import Path
import numpy as np

from models.trip import Trip
from models.destination import Destination
from models.expense import Expense
from models.transport import Transport
from models.travel_category import TravelCategory


# ==========================================
# TRIPWISE TRAVEL SYSTEM
# ==========================================

print("================================")
print("     TRIPWISE TRAVEL SYSTEM")
print("================================")


# ==========================================
# CO1 - TRIP DETAILS
# ==========================================

print("\nENTER TRIP DETAILS")

trip_id = int(input("Enter Trip ID: "))
city = input("Enter Destination City: ")

start_date = date.fromisoformat(
    input("Enter Start Date (YYYY-MM-DD): ")
)

end_date = date.fromisoformat(
    input("Enter End Date (YYYY-MM-DD): ")
)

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
    date.fromisoformat(
        input("Enter Expense Date (YYYY-MM-DD): ")
    ),
    input("Enter Expense Description: ")
)


# ==========================================
# DISPLAYING TRIPWISE REPORT
# ==========================================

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


# ==========================================
# MUTABILITY
# ==========================================

print("\n===== MUTABILITY =====")

expense1.amount = 6000.0

print("Updated Expense:")
print(expense1)


# ==========================================
# IMMUTABILITY
# ==========================================

print("\n===== IMMUTABILITY =====")

try:
    destination1.city = "Mumbai"

except Exception as e:
    print("Destination cannot be changed!")
    print("Error:", e)


print("\n===== CO1 COMPLETED =====")


# ==========================================
# CO2 - DATA MANAGEMENT
# ==========================================

print("\n================================")
print("       CO2 IMPLEMENTATION")
print("================================")


# Creating Data Folder

DATA_FOLDER = Path("Data")
DATA_FOLDER.mkdir(exist_ok=True)

JSON_FILE = DATA_FOLDER / "trips.json"
CSV_FILE = DATA_FOLDER / "trips.csv"


# 1. TYPED RECORD USING DATACLASS

@dataclass
class TripRecord:

    trip_id: int
    city: str
    start_date: str
    end_date: str
    transport_mode: str
    transport_cost: float
    expense_category: str
    expense_amount: float
    travel_category: str
    budget: float


# 2. SAMPLE RECORDS

sample_records = [

    TripRecord(
        101, "Goa",
        "2026-12-10", "2026-12-15",
        "Flight", 1500.0,
        "Hotel", 6000.0,
        "Vacation", 10000.0
    ),

    TripRecord(
        102, "Mumbai",
        "2026-12-18", "2026-12-21",
        "Train", 1200.0,
        "Food", 2000.0,
        "Business", 8000.0
    ),

    TripRecord(
        103, "Delhi",
        "2026-12-25", "2026-12-28",
        "Bus", 800.0,
        "Shopping", 3000.0,
        "Personal", 7000.0
    )

]


# 3. LIST

trip_records = [record for record in sample_records]

print("\nLIST - TRIP RECORDS")

for record in trip_records:
    print(record)


# 4. DICTIONARY

trip_dictionary = {
    record.trip_id: record.city
    for record in trip_records
}

print("\nDICTIONARY - TRIP ID AND CITY")
print(trip_dictionary)


# 5. SET

cities = {
    record.city
    for record in trip_records
}

print("\nSET - UNIQUE CITIES")
print(cities)


# 6. TUPLE

trip_dates = (
    sample_records[0].start_date,
    sample_records[0].end_date
)

print("\nTUPLE - TRIP DATES")
print(trip_dates)


# 7. CONVERTING RECORDS INTO DICTIONARIES

def record_to_dict(record):

    return {
        "trip_id": record.trip_id,
        "city": record.city,
        "start_date": record.start_date,
        "end_date": record.end_date,
        "transport_mode": record.transport_mode,
        "transport_cost": record.transport_cost,
        "expense_category": record.expense_category,
        "expense_amount": record.expense_amount,
        "travel_category": record.travel_category,
        "budget": record.budget
    }


# 8. JSON SAVE

def save_json(records):

    try:

        with open(JSON_FILE, "w") as file:

            json.dump(records, file, indent=4)

        print("JSON data saved successfully!")

    except (OSError, TypeError) as error:

        print("JSON Error:", error)


# 9. JSON LOAD

def load_json():

    try:

        if JSON_FILE.exists():

            with open(JSON_FILE, "r") as file:

                data = json.load(file)

                if isinstance(data, list):
                    return data

        return []

    except (OSError, json.JSONDecodeError) as error:

        print("JSON Loading Error:", error)
        return []


# 10. CSV SAVE

def save_csv(records):

    if not records:
        return

    try:

        with open(
            CSV_FILE, "w",
            newline=""
        ) as file:

            fields = list(records[0].keys())

            writer = csv.DictWriter(
                file,
                fieldnames=fields
            )

            writer.writeheader()
            writer.writerows(records)

        print("CSV data saved successfully!")

    except (OSError, csv.Error) as error:

        print("CSV Error:", error)


# 11. CSV LOAD

def load_csv():

    try:

        if CSV_FILE.exists():

            with open(
                CSV_FILE, "r",
                newline=""
            ) as file:

                reader = csv.DictReader(file)

                return list(reader)

        return []

    except (OSError, csv.Error) as error:

        print("CSV Loading Error:", error)
        return []


# INITIALIZE DATA

records = load_json()

if not records:

    records = [
        record_to_dict(record)
        for record in sample_records
    ]

    records.append({

        "trip_id": trip_id,
        "city": city,
        "start_date": str(start_date),
        "end_date": str(end_date),
        "transport_mode": transport_mode,
        "transport_cost": transport1.cost,
        "expense_category": expense1.category,
        "expense_amount": expense1.amount,
        "travel_category": category_name,
        "budget": 10000.0

    })

    save_json(records)
    save_csv(records)


# 12. INPUT VALIDATION

def get_positive_number(message):

    while True:

        try:

            value = float(input(message))

            if value <= 0:
                print("Enter a positive value!")
                continue

            return value

        except ValueError:

            print("Invalid number!")


def get_valid_date(message):

    while True:

        try:

            return date.fromisoformat(input(message))

        except ValueError:

            print("Enter date in YYYY-MM-DD format!")


# 13. ADD TRIP

def add_trip():

    try:

        new_id = int(input("Enter Trip ID: "))

        if any(
            int(record["trip_id"]) == new_id
            for record in records
        ):

            print("Trip ID already exists!")
            return

        new_city = input("Enter City: ").strip()

        if not new_city:
            print("City cannot be empty!")
            return

        new_start = get_valid_date(
            "Enter Start Date (YYYY-MM-DD): "
        )

        new_end = get_valid_date(
            "Enter End Date (YYYY-MM-DD): "
        )

        if new_end < new_start:
            print("Invalid date range!")
            return

        new_transport = input(
            "Enter Transport Mode: "
        )

        transport_cost = get_positive_number(
            "Enter Transport Cost: "
        )

        expense_category = input(
            "Enter Expense Category: "
        )

        expense_amount = get_positive_number(
            "Enter Expense Amount: "
        )

        travel_category = input(
            "Enter Travel Category: "
        )

        budget = get_positive_number(
            "Enter Trip Budget: "
        )

        new_record = {

            "trip_id": new_id,
            "city": new_city,
            "start_date": str(new_start),
            "end_date": str(new_end),
            "transport_mode": new_transport,
            "transport_cost": transport_cost,
            "expense_category": expense_category,
            "expense_amount": expense_amount,
            "travel_category": travel_category,
            "budget": budget

        }

        records.append(new_record)

        save_json(records)
        save_csv(records)

        print("Trip Added Successfully!")

    except ValueError:

        print("Invalid Input!")


# 14. VIEW TRIPS

def view_trips():

    print("\n===== ALL TRIPS =====")

    for record in records:

        print("\n----------------")

        for key, value in record.items():

            print(key, ":", value)


# 15. SEARCH TRIP

def search_trip():

    try:

        search_id = int(
            input("Enter Trip ID: ")
        )

        for record in records:

            if int(record["trip_id"]) == search_id:

                print("\nTrip Found!")

                print(record)
                return

        print("Trip Not Found!")

    except ValueError:

        print("Invalid Trip ID!")


# 16. UPDATE TRIP

def update_trip():

    try:

        update_id = int(
            input("Enter Trip ID: ")
        )

        for record in records:

            if int(record["trip_id"]) == update_id:

                amount = get_positive_number(
                    "Enter New Expense Amount: "
                )

                record["expense_amount"] = amount

                save_json(records)
                save_csv(records)

                print("Trip Updated Successfully!")
                return

        print("Trip Not Found!")

    except ValueError:

        print("Invalid Input!")


# 17. DATA ANALYSIS

def show_analysis():

    if not records:
        print("No records available!")
        return

    total_cost = 0

    for record in records:

        cost = (
            float(record["transport_cost"])
            + float(record["expense_amount"])
        )

        total_cost += cost

        print(
            record["city"],
            "Total Cost:",
            cost
        )

    print("Total Cost:", total_cost)

    print(
        "Average Cost:",
        total_cost / len(records)
    )


# 18. DATA CLEANING

def clean_records():

    global records

    cleaned = []
    seen_ids = set()

    for record in records:

        try:

            trip_key = int(record["trip_id"])

            if trip_key in seen_ids:
                continue

            if (
                float(record["transport_cost"]) < 0
                or float(record["expense_amount"]) < 0
            ):
                continue

            seen_ids.add(trip_key)
            cleaned.append(record)

        except (ValueError, TypeError, KeyError):

            continue

    records = cleaned

    save_json(records)
    save_csv(records)

    print("Data Cleaning Completed!")


# ==========================================
# CO2 MENU
# ==========================================

while True:

    print("\n================================")
    print("       TRIPWISE CO2 MENU")
    print("================================")

    print("1. Add New Trip")
    print("2. View All Trips")
    print("3. Search Trip")
    print("4. Update Trip")
    print("5. Show Trip Analysis")
    print("6. Clean Data")
    print("7. View JSON Data")
    print("8. View CSV Data")
    print("9. Exit CO2")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_trip()

    elif choice == "2":
        view_trips()

    elif choice == "3":
        search_trip()

    elif choice == "4":
        update_trip()

    elif choice == "5":
        show_analysis()

    elif choice == "6":
        clean_records()

    elif choice == "7":
        print(load_json())

    elif choice == "8":
        print(load_csv())

    elif choice == "9":
        print("CO2 Completed!")
        break

    else:
        print("Invalid Choice!")


# ==========================================
# CO3 - NUMPY IMPLEMENTATION
# ==========================================

print("\n================================")
print("       CO3 - NUMPY ANALYSIS")
print("================================")


# 1. LOADING TRIP DATA

trip_data = load_json()

if trip_data:

    # 2. NUMPY ARRAYS

    trip_ids = np.array([
        int(record["trip_id"])
        for record in trip_data
    ])

    transport_costs = np.array([
        float(record["transport_cost"])
        for record in trip_data
    ])

    expense_amounts = np.array([
        float(record["expense_amount"])
        for record in trip_data
    ])

    budgets = np.array([
        float(record["budget"])
        for record in trip_data
    ])


    # 3. DISPLAY ARRAYS

    print("\n===== NUMPY ARRAYS =====")

    print("Trip IDs:", trip_ids)

    print("Transport Costs:", transport_costs)

    print("Expense Amounts:", expense_amounts)

    print("Budgets:", budgets)


    # 4. ARRAY SHAPE

    print("\n===== ARRAY SHAPE =====")

    print("Trip ID Shape:", trip_ids.shape)

    print("Transport Shape:", transport_costs.shape)

    print("Expense Shape:", expense_amounts.shape)


    # 5. ARRAY DATA TYPE

    print("\n===== DATA TYPE =====")

    print("Trip ID Type:", trip_ids.dtype)

    print("Transport Cost Type:", transport_costs.dtype)

    print("Expense Amount Type:", expense_amounts.dtype)


    # 6. STATISTICAL OPERATIONS

    print("\n===== STATISTICAL OPERATIONS =====")

    print("Total Transport Cost:",
          np.sum(transport_costs))

    print("Total Expense:",
          np.sum(expense_amounts))

    print("Average Expense:",
          np.mean(expense_amounts))

    print("Maximum Expense:",
          np.max(expense_amounts))

    print("Minimum Expense:",
          np.min(expense_amounts))

    print("Standard Deviation:",
          np.std(expense_amounts))


    # 7. VECTORIZED CALCULATIONS

    print("\n===== VECTORIZATION =====")

    total_trip_costs = (
        transport_costs + expense_amounts
    )

    print("Total Trip Costs:", total_trip_costs)


    # 8. BROADCASTING

    print("\n===== BROADCASTING =====")

    extra_charges = 500

    updated_costs = total_trip_costs + extra_charges

    print("Original Costs:", total_trip_costs)

    print("Extra Charges:", extra_charges)

    print("Updated Costs:", updated_costs)


    # 9. BUDGET COMPARISON

    print("\n===== BUDGET COMPARISON =====")

    remaining_budget = budgets - total_trip_costs

    print("Budgets:", budgets)

    print("Remaining Budget:", remaining_budget)


    # 10. PYTHON LOOP COMPARISON

    print("\n===== LOOP COMPARISON =====")

    print("NumPy Result:")

    print(total_trip_costs * 2)

    print("Python Loop Result:")

    loop_result = []

    for cost in total_trip_costs:

        loop_result.append(cost * 2)

    print(loop_result)


else:

    print("No trip data available for NumPy analysis.")


print("\n================================")
print("     TRIPWISE PROJECT COMPLETED")
print("================================")
