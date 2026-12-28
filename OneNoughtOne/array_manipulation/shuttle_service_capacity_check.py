"""
You are managing a shuttle service that operates along a single, one-way route 
with a fixed maximum passenger capacity. The shuttle travels in only one direction 
and cannot reverse course. Your goal is to determine whether the shuttle can 
successfully accommodate all passenger bookings 
without ever exceeding its seating capacity at any point during the journey.

You are given:
• An integer maxCapacity representing the total number of available seats on the shuttle.
• A 2D array bookings where each element 
bookings[i] = [passengers, pickupStop, dropoffStop] represents a booking request:
    • passengers: The number of passengers in this booking.
    • pickupStop: The stop number where these passengers will board the shuttle.
    • dropoffStop: The stop number where these passengers will exit the shuttle.

All stop locations are represented as non-negative integers i
ndicating their position along the route. Passengers board at the pickup stop 
and exit at the dropoff stop. Crucially, passengers who exit 
at a given stop do so before new passengers board at the same stop.

Return true if all bookings can be fulfilled without exceeding 
the shuttle's capacity at any stop along the route, otherwise return false.

Example 1:
Input: bookings = [[2,1,5],[3,3,7]], maxCapacity = 4
Output: false

Example 2:
Input: bookings = [[2,1,5],[3,3,7]], maxCapacity = 5
Output: true

Example 3:
Input: bookings = [[3,2,7]], maxCapacity = 5
Output: true
"""
