
team_a_points = 45
team_b_points = 38
team_c_points = 52
num_teams = 3

total_points = team_a_points + team_b_points + team_c_points
average_points = total_points / num_teams

print("Total Points:", total_points)
print("Average Points:", round(average_points, 2))

total_stars = total_points // 5
stars_per_box = 10

full_boxes = total_stars // stars_per_box
leftover_stars = total_stars % stars_per_box

print("Total Stars Earned:", total_stars)
print("Full Boxes:", full_boxes)
print("Leftover Stars:", leftover_stars)

last_week_total = 120
is_higher = total_points > last_week_total
is_same = total_points == last_week_total

print("Higher score than last week?", is_higher)
print("Same score as last week?", is_same)

bonus_points = 15
penalty_points = 5

total_points += bonus_points    
total_points -= penalty_points   

print("Updated Total Points:", total_points)



