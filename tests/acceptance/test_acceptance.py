from drivers.booking_driver import BookingDriver


def test_successful_booking():
    # Given
    driver = BookingDriver()
    driver.create_movie("Get Rich or Die Tryin'", 20)
    driver.create_customer("Jaspreet", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.is_booking_successful()
    assert driver.get_remaining_seats() == 18
    assert driver.get_booking_status_message() == "Booking successful"


def test_underage_customer():
    # Given
    driver = BookingDriver()
    driver.create_movie("Get Rich or Die Tryin'", 20)
    driver.create_customer("Jagvir", 12)

    # When
    driver.book_tickets(2)

    # Then
    assert not driver.is_booking_successful()
    assert driver.get_remaining_seats() == 20
    assert driver.get_booking_status_message() == "Customer does not meet age requirement"


def test_invalid_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("Get Rich or Die Tryin'", 20)
    driver.create_customer("Karan", 25)

    # When
    driver.book_tickets(0)

    # Then
    assert not driver.is_booking_successful()
    assert driver.get_remaining_seats() == 20
    assert driver.get_booking_status_message() == "Invalid ticket quantity"


def test_insufficient_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("Get Rich or Die Tryin'", 5)
    driver.create_customer("Krysta", 25)

    # When
    driver.book_tickets(6)

    # Then
    assert not driver.is_booking_successful()
    assert driver.get_remaining_seats() == 5
    assert driver.get_booking_status_message() == "Not enough seats available"


def test_sold_out_movie():
    # Given
    driver = BookingDriver()
    driver.create_movie("Get Rich or Die Tryin'", 0)
    driver.create_customer("Jagvir", 25)

    # When
    driver.book_tickets(1)

    # Then
    assert not driver.is_booking_successful()
    assert driver.get_remaining_seats() == 0
    assert driver.get_booking_status_message() == "Movie sold out"


def test_booking_at_minimum_eligible_age():
    # Given
    driver = BookingDriver()
    driver.create_movie("Get Rich or Die Tryin'", 20)
    driver.create_customer("Karan", 13)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.is_booking_successful()
    assert driver.get_remaining_seats() == 18
    assert driver.get_booking_status_message() == "Booking successful"


def test_successful_bookings_by_multiple_customers():
    # Given
    driver = BookingDriver()
    driver.create_movie("Get Rich or Die Tryin'", 20)
    driver.create_customer("Jaspreet", 25)

    # When
    driver.book_tickets(4)
    first_booking_success = driver.is_booking_successful()

    driver.create_customer("Krysta", 30)
    driver.book_tickets(6)
    second_booking_success = driver.is_booking_successful()

    # Then
    assert first_booking_success
    assert second_booking_success
    assert driver.get_remaining_seats() == 10