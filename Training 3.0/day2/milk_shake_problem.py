# Milkshake Party Problem
# You're organizing a milkshake party and need
# to calculate the total cost and determine if you
# have enough ingredients. You have a list of
# flavors, their costs per serving, and the number
# of servings you have for each flavor. You also
# know how many guests are coming and how
# many servings each guest will have.

# Write a function called`milkshake_party_planner` that takes the
# following parameters:- flavors: a list of milkshake flavors- costs: a list of costs per serving for each
# flavor- servings: a list of available servings for each
# flavor- guests: the number of guests attending the
# party- servings_per_guest: the number of servings
# each guest will have
# The function should return a tuple containing:
# 1. The total cost of the party
# 2. A boolean indicating whether there are
# enough servings for all guests
# 2025

# if there aren't enough servings, the total cost
# should be calculated based on the available
# servings.
# Sample Input:
# flavors = ["Chocolate", "Vanilla", "Strawberry"]
# costs = [2.0, 1.5, 1.8]
# servings = [10, 15, 12]
# guests = 8
# servings_per_guest = 2
# Sample Output:
# (29.0, True)

flavors = ["Chocolate", "Vanilla", "Strawberry"]
costs = [2.0, 1.5, 1.8]
servings = [10, 15, 12]
li = []
guests = 8
servings_per_guest = 2

def party():
    cost = 0
    k=0
    total_serve = guests*servings_per_guest
    for i in range(len(servings)):
        if total_serve == 0:
            break
        available = servings[i]
        required = min(available, total_serve)
        cost += required * costs[i]
        total_serve -= required
    print("Total cost:", cost)
    print(total_serve==0)
party()
# l53 l1109 l56