
class Event:
    def __init__(self, event_name, seats):
        self.event_name = event_name
        self.seats = seats

    def seat_available(self, ticket):
        return self.seats >= ticket

    def book_seat(self, ticket):
        if self.seat_available(ticket):
            self.seats -= ticket
            return True
        return False

    def cancel_booking(self, ticket):
        self.seats += ticket


class Customer:
    registered_emails = []  

    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.booked_tickets = {}   
        self.operations = []

    def register(self):
        if self.email in Customer.registered_emails:
            print(f"{self.name} is already registered.")
        elif not self.name.strip() or not self.email.strip():
            print("Invalid input.")
        else:
            Customer.registered_emails.append(self.email)
            print(f"{self.name} registered successfully.")
            self.operations.append("Registered")

    def book_seat(self, event, ticket):
        if self.email not in Customer.registered_emails:
            print("You must register first.")
            return

        if event.book_seat(ticket):
            self.booked_tickets[event] = self.booked_tickets.get(event, 0) + ticket
            print(f"{ticket} seats booked for {event.event_name}.")
            self.operations.append(f"Booked {ticket} for {event.event_name}")
        else:
            print("Not enough seats available.")

    def cancel_booking(self, event, ticket):
        if event in self.booked_tickets and self.booked_tickets[event] >= ticket:
            event.cancel_booking(ticket)
            self.booked_tickets[event] -= ticket
            print(f"{ticket} seats cancelled for {event.event_name}.")
            self.operations.append(f"Cancelled {ticket} for {event.event_name}")
        else:
            print("You don't have that many booked tickets.")

    def operation_history(self):
        if self.operations:
            for op in self.operations:
                print(op)
        else:
            print("No operations performed.")



food_festival = Event("Food Festival", 5)

customer1 = Customer("Hadia Siddiqui", "hadia@gmail.com")

customer1.register()
customer1.book_seat(food_festival, 3)
customer1.book_seat(food_festival, 3) 
customer1.cancel_booking(food_festival, 1)

customer1.operation_history()

print("Remaining seats:", food_festival.seats)