"""
    Project: School Trip
    
    To do: Round up without using if
"""

studentCount = 47
teacherCount = 3
minibusCapacity = 14
minibusRentalFee = 1750 # TL
museumTicketPrice = 85.5 # Museum ticket is 85.5 TL per person (including teachers)

totalPeopleCount = studentCount + teacherCount
requiredMinibuses = totalPeopleCount // minibusCapacity
requiredMinibusesTest = requiredMinibuses * minibusCapacity - totalPeopleCount # Here I multiplied the number of minibuses needed by the maximum number of people that fit in a minibus and subtracted the total number of people. If the result is a negative number and this negative number is less than -14, that is, if numbers like -15, -16 come out, 2 minibuses are needed, but if it is greater than -14, 1 minibus is needed. Since the result is -8, 1 minibus is needed
requiredMinibuses2 = requiredMinibuses + 1
emptySeatCount = requiredMinibuses2 * minibusCapacity - totalPeopleCount
totalMinibusCost = requiredMinibuses2 * minibusRentalFee
totalTicketCost = totalPeopleCount * museumTicketPrice
totalCost = totalMinibusCost + totalTicketCost
costPerStudent = totalCost / studentCount
print(requiredMinibusesTest)
print(requiredMinibuses)
print("Number of minibuses needed:",requiredMinibuses2,"minibuses")
print("Number of empty seats:",emptySeatCount,"seats")
print("Total minibus rental cost:",totalMinibusCost,"TL")
print("Total ticket cost:",totalTicketCost,"TL")
print("Total cost:",totalCost,"TL")
print("Price per student:",round(costPerStudent,2),"TL")