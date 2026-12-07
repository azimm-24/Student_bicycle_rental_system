import math


class BicycleRental:
    """Manage student bicycle rentals."""

    def __init__(self):
        # A list stores all rental records created during this session.
        self.rentals = []

    def register_student(self):
        """Ask for and validate the student's name and ID."""
        while True:
            name = input("Enter student name: ").strip()
            student_id = input("Enter student ID: ").strip()

            if name == "" or student_id == "":
                print("Error: Please enter both student name and student ID.")
            else:
                # A tuple keeps the two student details together.
                return (name, student_id)

    def select_bicycle(self):
        """Let the student choose a bicycle and return its hourly rate."""
        while True:
            print("\nBICYCLE OPTIONS")
            print("1. Normal Bicycle - AED 5 per hour")
            print("2. Electric Bicycle - AED 10 per hour")

            choice = input("Choose bicycle (1 or 2): ").strip()

            if choice == "1":
                return ("Normal", 5)
            elif choice == "2":
                return ("Electric", 10)
            else:
                print("Invalid choice. Please select 1 or 2.")

    def get_duration(self):
        """Ask for a positive, finite rental duration."""
        while True:
            try:
                duration = float(input("Enter rental duration in hours: "))

                if math.isfinite(duration) and duration > 0:
                    return duration
                else:
                    print("Error: Enter a duration greater than zero.")

            except ValueError:
                print("Error: Please enter a valid number.")

    def calculate_cost(self, duration, rate):
        """Calculate the total rental cost."""
        return duration * rate

    def generate_receipt(self, rental):
        """Display the details of one rental."""
        print("\n========== RENTAL RECEIPT ==========")
        print("Student Name:", rental["name"])
        print("Student ID:", rental["student_id"])
        print("Bicycle Type:", rental["bicycle"])
        print("Duration: {} hours".format(rental["duration"]))
        print("Hourly Rate: AED {:.2f}".format(rental["rate"]))
        print("------------------------------------")
        print("Total Cost: AED {:.2f}".format(rental["total"]))
        print("====================================")

    def rent_bicycle(self):
        """Collect details, calculate the cost and save the rental in memory."""
        student_details = self.register_student()
        bicycle, rate = self.select_bicycle()
        duration = self.get_duration()

        total = self.calculate_cost(duration, rate)

        # A dictionary stores the details of one rental.
        rental = {
            "name": student_details[0],
            "student_id": student_details[1],
            "bicycle": bicycle,
            "duration": duration,
            "rate": rate,
            "total": total
        }

        # Add the completed rental only after all inputs are valid.
        self.rentals.append(rental)

        print("\nRental completed successfully!")
        self.generate_receipt(rental)

    def view_rental_history(self):
        """Display all rentals matching the entered student ID."""
        student_id = input("\nEnter student ID: ").strip()

        if student_id == "":
            print("Error: Please enter a student ID.")
            return

        found = False

        for rental in self.rentals:
            if rental["student_id"] == student_id:
                self.generate_receipt(rental)
                found = True

        if found == False:
            print("No rental records found for this student.")


# Main program
system = BicycleRental()

while True:
    print("\n===== STUDENT BICYCLE RENTAL SYSTEM =====")
    print("1. Rent a Bicycle")
    print("2. View Rental History")
    print("3. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        system.rent_bicycle()

    elif choice == "2":
        system.view_rental_history()

    elif choice == "3":
        print("\nThank you for using the Bicycle Rental System!")
        break

    else:
        print("Invalid option. Please try again.")
