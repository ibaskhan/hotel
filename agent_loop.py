
# Simulated actions the model picks at each step.
plan = ["check_menu", "make_bill", "DONE"]

# Run at most 3 steps for safety.
for step in range(3):

    # Pick the current action.
    action = plan[step]

    # Stop early when the agent says DONE.
    if action == "DONE":

        # Print completion message.
        print(f"Finished at step {step + 1}")

        # Exit the loop.
        break
