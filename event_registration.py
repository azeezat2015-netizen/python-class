import csv
import re 

class Attendee:
    total_registered = 0

    def __init__(self, name, email, phone, ticket_type):
        self.name = name
        self.email = email
        self.phone = phone
        self.ticket_type = ticket_type
        Attendee.total_registered += 1

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.ticket_type}"

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "ticket_type": self.ticket_type,
        }


class Session:
    def __init__(self, title, speaker, capacity):
        self.title = title
        self.speaker = speaker
        self.capacity = capacity
        self.attendees = []

    def __str__(self):
        return f"{self.title} by {self.speaker} - {len(self.attendees)}/{self.capacity} seats taken"

    def is_full(self):
        return len(self.attendees) >= self.capacity

    def available_seats(self):
        return self.capacity - len(self.attendees)

    def add_attendee(self, attendee):
        if attendee.email in self.attendees:
            print("Already signed up for this session.")
            return False
        if self.is_full():
            print("Sorry, this session is full.")
            return False
        self.attendees.append(attendee.email)
        return True

    def remove_attendee(self, email):
        if email in self.attendees:
            self.attendees.remove(email)
            return True
        return False


def is_valid_email(email):
    pattern = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None


def is_valid_phone(phone):
    return phone.isdigit() and 10 <= len(phone) <= 11


def register_attendee(attendees):
    name = input("Name: ").strip()
    email = input("Email: ").strip().lower()
    phone = input("Phone: ").strip()
    ticket_type = input("Ticket type (Regular/VIP): ").strip().lower()

    if not is_valid_email(email):
        print("Invalid email. Example: name@email.com")
        return
    if not is_valid_phone(phone):
        print("Invalid phone. Use 10-11 digits, numbers only.")
        return
    if email in attendees:
        print("That email is already registered.")
        return

    if ticket_type == "vip":
        ticket_type = "VIP"
    elif ticket_type == "regular":
        ticket_type = "Regular"
    else:
        print("Ticket type must be Regular or VIP.")
        return

    attendees[email] = Attendee(name, email, phone, ticket_type)
    print("Registered:", attendees[email])


def sign_up_for_session(attendees, sessions):
    email = input("Your email: ").strip().lower()
    if email not in attendees:
        print("Email not found. Register first.")
        return

    title = input("Session title: ").strip()
    if title not in sessions:
        print("Session not found.")
        return

    if sessions[title].add_attendee(attendees[email]):
        print("Signed up for", title)


def search_attendee(attendees, query):
    query = query.lower()
    matches = []
    for attendee in attendees.values():
        if query in attendee.name.lower() or query in attendee.email.lower():
            matches.append(attendee)
    return matches


def find_attendee_sessions(sessions, email):
    found = []
    for title, session in sessions.items():
        if email in session.attendees:
            found.append(title)
    return found


def save_attendees(attendees, filename="attendees.csv"):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "email", "phone", "ticket_type"])
        writer.writeheader()
        for attendee in attendees.values():
            writer.writerow(attendee.to_dict())


def load_attendees(filename="attendees.csv"):
    attendees = {}
    try:
        with open(filename, newline="") as f:
            for row in csv.DictReader(f):
                attendees[row["email"]] = Attendee(
                    row["name"], row["email"], row["phone"], row["ticket_type"]
                )
    except FileNotFoundError:
        pass
    return attendees


def event_summary(sessions, attendees):
    print("\n=== EVENT SUMMARY ===")
    total_signups = 0
    for session in sessions.values():
        taken = len(session.attendees)
        total_signups += taken
        flag = " [FULL]" if session.is_full() else ""
        print(f"{session.title} - {session.speaker} - {taken}/{session.capacity} seats{flag}")

    vip_count = 0
    for attendee in attendees.values():
        if attendee.ticket_type == "VIP":
            vip_count += 1

    print(f"\nTotal registered attendees: {len(attendees)}")
    print(f"Total session sign-ups: {total_signups}")
    print(f"VIP attendees: {vip_count}")


def main():
    attendees = load_attendees()
    sessions = {
        "Intro to AI": Session("Intro to AI", "Dr. Ifeanyi", 30),
        "Web Basics": Session("Web Basics", "Chukwuma Pete", 2),
        "Data Skills": Session("Data Skills", "Sarah Peterson", 15),
    }

    while True:
        print("\n1) Register Attendee")
        print("2) Sign Up for Session")
        print("3) Search Attendee")
        print("4) Event Summary")
        print("5) Save & Exit")

        try:
            choice = int(input("Choose 1-5: "))
        except ValueError:
            print("Please type a number from 1 to 5.")
            continue

        if choice == 1:
            register_attendee(attendees)
        elif choice == 2:
            sign_up_for_session(attendees, sessions)
        elif choice == 3:
            query = input("Search name or email: ")
            results = search_attendee(attendees, query)
            if results:
                for attendee in results:
                    print(attendee)
            else:
                print("No matches.")
        elif choice == 4:
            event_summary(sessions, attendees)
        elif choice == 5:
            save_attendees(attendees)
            print("Saved. Goodbye!")
            break
        else:
            print("Choose a number from 1 to 5.")


main()