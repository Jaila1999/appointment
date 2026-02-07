class Appointment:
    def __init__(self, client_name, date, time):
        self.client_name = client_name
        self.date = date
        self.time = time

    def __str__(self):
        return f"{self.client_name} - {self.date} at {self.time}"


class ScheduleManager:
    def __init__(self):
        self.appointments = []

    def add_appointment(self, appointment):
        for existing in self.appointments:
            if existing.date == appointment.date and existing.time == appointment.time:
                print("Conflict detected. Appointment not scheduled.")
                return False

        self.appointments.append(appointment)
        print("Appointment scheduled successfully.")
        return True

    def view_appointments(self):
        if not self.appointments:
            print("No appointments scheduled.")
        else:
            for appt in self.appointments:
                print(appt)


# Prototype Demo
schedule = ScheduleManager()

appt1 = Appointment("Mr. Johnson", "2026-02-10", "10:00 AM")
appt2 = Appointment("Ms. Lee", "2026-02-10", "10:00 AM")

schedule.add_appointment(appt1)
schedule.add_appointment(appt2)

schedule.view_appointments()