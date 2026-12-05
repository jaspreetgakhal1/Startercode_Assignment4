Feature: Movie Ticket Booking

Scenario: Successful booking
Given a movie has 20 seats AND a customer is 25 years old
When 2 tickets are booked
Then booking succeeds

Scenario: Underage customer
Given a movie has 20 seats AND a customer is 12 years old
When 2 tickets are requested 
Then booking fails

Scenario: Invalid ticket quantity
Given a movie has 20 seats AND a customer is 25 years old
When 0 tickets are requested
Then booking fails


Scenario: Insufficient seats
Given a movie has 5 seats AND a customer is 25 years old
When 6 tickets are requested 
Then booking fails

Scenario: Sold out movie
Given a movie has 0 seats AND a customer is 25 years old
When 1 ticket is requested 
Then booking fails 

Scenario: Booking at minimum eligible age 
Given a movie has 20 seats AND a customer is 13 years old 
When two tickets are booked
Then the booking is successful 

Scenario: Successful bookings by multiple customers 
Given a movie has 20 seats
AND a customer is 25 years old AND another customer is 30 years old
When the first customer books 4 tickets AND the second customer books 6 tickets
Then both bookings succeed.
