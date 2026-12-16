
# A fake plan that never says done.
plan = ["check_menu", "make_bill", "check_menu", "make_bill"]

# Allow at most three turns in this loop.
max_turns = 3

# Run the loop for at most max_turns turns.
for turn in range(max_turns):

    # Pick the action planned for this turn.
    action = plan[turn]

    # Print the turn number and its action.
    print(turn, action)

# Print the safe-stop message after the loop.
print("Stopped: max turns reached")
