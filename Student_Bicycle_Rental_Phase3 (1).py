import gradio as gr
import json
import os
import math


class BicycleRental:
    def __init__(self):
        # The JSON file is kept in the same folder as this Python file.
        self.file_name = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "bicycle_rentals.json"
        )
        self.rentals = self.load_rentals()

    def load_rentals(self):
        # Read previously saved rentals when the program starts.
        try:
            with open(self.file_name, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []

    def save_rentals(self):
        # Save all rental records in JSON format.
        with open(self.file_name, "w") as file:
            json.dump(self.rentals, file, indent=4)

    def calculate_cost(self, duration, rate):
        return duration * rate

    def add_rental(self, rental):
        self.rentals.append(rental)
        self.save_rentals()

    def find_student_rentals(self, student_id):
        matching_rentals = []
        for rental in self.rentals:
            if rental["student_id"] == student_id:
                matching_rentals.append(rental)
        return matching_rentals


rental_system = BicycleRental()


def start_rental(student_name, student_id):
    student_name = str(student_name).strip()
    student_id = str(student_id).strip()

    if student_name == "":
        return None, "Please enter the student name.", []
    if student_id == "":
        return None, "Please enter the student ID.", []

    # A tuple keeps the two student details together.
    student_details = (student_name, student_id)
    order = {
        "student_name": student_details[0],
        "student_id": student_details[1]
    }

    return order, "Rental started for " + student_name + ".", []


def confirm_rental(order, bicycle_type, duration):
    if order is None:
        return "Please start a rental first.", []

    if bicycle_type == "Normal":
        rate = 5
    elif bicycle_type == "Electric":
        rate = 10
    else:
        return "Please select a bicycle type.", []

    # Validate the duration without losing the active order.
    try:
        hours = float(duration)
    except (TypeError, ValueError):
        return "Please enter a valid number for the rental duration.", []

    if not math.isfinite(hours) or hours <= 0:
        return "Please enter a duration greater than zero.", []

    total = rental_system.calculate_cost(hours, rate)

    # A dictionary stores the details of one rental.
    rental = {
        "student_name": order["student_name"],
        "student_id": order["student_id"],
        "bicycle_type": bicycle_type,
        "duration": hours,
        "hourly_rate": rate,
        "total_cost": round(total, 2)
    }

    rental_system.add_rental(rental)

    receipt = (
        "## Student Bicycle Rental Receipt\n"
        f"**Student name:** {rental['student_name']}  \n"
        f"**Student ID:** {rental['student_id']}  \n"
        f"**Bicycle:** {rental['bicycle_type']}  \n"
        f"**Duration:** {rental['duration']:g} hour(s)  \n"
        f"**Hourly rate:** AED {rental['hourly_rate']:.2f}  \n"
        f"**Total cost:** AED {rental['total_cost']:.2f}  \n\n"
        "Rental saved successfully."
    )

    cart = [[
        rental["bicycle_type"],
        rental["duration"],
        f"AED {rental['hourly_rate']:.2f}",
        f"AED {rental['total_cost']:.2f}"
    ]]

    return receipt, cart


def view_history(student_id):
    student_id = str(student_id).strip()

    if student_id == "":
        return "Please enter the student ID.", []

    records = rental_system.find_student_rentals(student_id)

    if len(records) == 0:
        return "No rental records were found for this student ID.", []

    history_rows = []
    for rental in records:
        history_rows.append([
            rental["student_name"],
            rental["bicycle_type"],
            rental["duration"],
            f"AED {rental['hourly_rate']:.2f}",
            f"AED {rental['total_cost']:.2f}"
        ])

    message = f"Found {len(records)} rental record(s) for student ID {student_id}."
    return message, history_rows


with gr.Blocks(title="Student Bicycle Rental System") as app:
    gr.Markdown("# Student Bicycle Rental System")
    gr.Markdown("Campus bicycle rental application")

    # Gradio State keeps the current student's order while the app is open.
    current_order = gr.State(value=None)

    with gr.Row():
        student_name = gr.Textbox(label="Student Name", placeholder="Enter student name")
        student_id = gr.Textbox(label="Student ID", placeholder="Enter student ID")

    start_button = gr.Button("Start Rental")
    status = gr.Textbox(label="Status", interactive=False)

    with gr.Row():
        bicycle_type = gr.Dropdown(
            choices=["Normal", "Electric"],
            value="Normal",
            label="Bicycle Type"
        )
        duration = gr.Textbox(label="Rental Duration (hours)", placeholder="Example: 2")

    confirm_button = gr.Button("Confirm Rental")
    cart_table = gr.Dataframe(
        headers=["Bicycle", "Duration (hours)", "Hourly Rate", "Total"],
        datatype=["str", "number", "str", "str"],
        value=[],
        label="Current Rental",
        interactive=False
    )
    receipt = gr.Markdown(label="Rental Receipt")

    history_button = gr.Button("View Rental History")
    history_status = gr.Textbox(label="History Status", interactive=False)
    history_table = gr.Dataframe(
        headers=["Student Name", "Bicycle", "Duration (hours)", "Hourly Rate", "Total"],
        datatype=["str", "str", "number", "str", "str"],
        value=[],
        label="Saved Rental History",
        interactive=False
    )

    start_button.click(
        fn=start_rental,
        inputs=[student_name, student_id],
        outputs=[current_order, status, cart_table]
    )

    confirm_button.click(
        fn=confirm_rental,
        inputs=[current_order, bicycle_type, duration],
        outputs=[receipt, cart_table]
    )

    history_button.click(
        fn=view_history,
        inputs=[student_id],
        outputs=[history_status, history_table]
    )


if __name__ == "__main__":
    app.launch()
