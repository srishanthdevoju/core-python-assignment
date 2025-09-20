def available_seats(total, booked):
    return [seat for seat in range(1, total+1) if seat not in booked]
def book_seat(booked, seat):
    if seat in booked:
        print(f"Seat {seat} is already booked!")
    else:
        booked.append(seat)
def cancel_seat(booked, seat):
    if seat in booked:
        booked.remove(seat)
    else:
        print(f"Seat {seat} was not booked.")

total_seats = int(input("Enter total number of seats: "))
booked_seats = list(map(int, input("Enter initially booked seats : ").split()))
book_seat_num = int(input("Enter seat number to book: "))
book_seat(booked_seats, book_seat_num)
cancel_seat_num = int(input("Enter seat number to cancel: "))
cancel_seat(booked_seats, cancel_seat_num)
print("Available seats:", available_seats(total_seats, booked_seats))
