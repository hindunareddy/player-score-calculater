# Player Score Calculator

# 1. Input Collection
name = input("Enter player name: ")

# 2. Numeric Input Processing
games_played = int(input("Enter number of games played: "))

# 3. Score Data Entry
total_score = int(input("Enter total score: "))

# 4. Computation
average_score = total_score / games_played

# 5. Output Display
print("\n--- Player Score Summary ---")
print(f"Player: {name}")
print(f"Games Played: {games_played}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score}")
