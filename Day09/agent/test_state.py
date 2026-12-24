from state import*

state = create_state("Generate apassword and tell me the current time")

print("initial State", state)

add_action(state, "generate_password")

record_observation(state, "generate_password", "Password : X#shds7FD")

next_step(state)
print("\nstate after 1 iteration",state)

finish(state, "Password: X#shds7FD\nCuttent time: 10:35 AM")

print("\n Final State", state)