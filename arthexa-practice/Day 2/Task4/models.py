# Task 4 Abstraction and Modelling

# 1 Train ticket model------------------------------------------

ticket = {
    "passenger": "Saket Kulthe",
    "from": "Nashik",
    "to": "Mumbai",
    "date": "2027-01-05",
    "seat": 14
}

# Important details

# Passenger name identifies the traveller
# From specifies the starting station
# To specifies the destination station
# Date specifies the journey date
# Seat specifies the allocated seat number

# Ignored details

# Passenger height is unnecessary for the ticket summary
# Passenger weight is unnecessary for the ticket summary
# Train colour does not affect journey details
# Engine specifications are unnecessary for the summary


# 2 Ticket summary function

def ticket_summary(ticket):
    return (
        f"{ticket['passenger']}: "
        f"{ticket['from']} to {ticket['to']} "
        f"on {ticket['date']}, seat {ticket['seat']}"
    )


print("Train Ticket Summary")
print(ticket_summary(ticket))


# 3 Cricket innings model ----------------------------------------------------

innings = {
    "team": "India",
    "runs": 180,
    "wickets": 4,
    "overs": 20
}


# 4 Run rate function (Assumes a positive number of completed overs)

def run_rate(runs, overs):
    return runs / overs


rate = run_rate(innings["runs"], innings["overs"])

print("\nCricket Innings Summary")
print("Team:", innings["team"])
print("Runs:", innings["runs"])
print("Wickets:", innings["wickets"])
print("Overs:", innings["overs"])
print("Run Rate:", rate)