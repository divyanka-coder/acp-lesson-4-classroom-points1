

team1 = 120
team2 = 95
team3 = 140
team4 = 110
team5 = 85
team6 = 100
 

total = team1 + team2 + team3 + team4 + team5 + team6
average = total / 6
 
print("Total points       :", total)
print("Average per team   :", average)
 

stars_per_point = 6
reward_stars = total * stars_per_point
print("Total reward stars :", reward_stars)
 

boxes = reward_stars // 25
leftover = reward_stars % 25
 
print("Full boxes packed  :", boxes)
print("Leftover stars     :", leftover)
 

last_week = 5600
 
print("Better than last week? :", total > last_week)
print("Same as last week?     :", total == last_week)
print("At least as good?      :", total >= last_week)
 

total += 30
print("After bonus points :", total)
 

total -= 15
print("After missed tasks :", total)
 

reward_stars = total * stars_per_point
boxes = reward_stars // 25
 
print("Final boxes packed :", boxes)
