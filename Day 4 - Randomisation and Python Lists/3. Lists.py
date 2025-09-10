states_of_america=['California','Texas','Florida']

# Adding/Appending New Item into the List
states_of_america.append('Virginia')

states_of_america.extend(['Massachusetts','Alaska','North Carolina'])

# 0 is called index or Offset
print(states_of_america[0])

# -ve indexes prints values from end
print(states_of_america[-1])

# Using Loop to print all states in List
for state in states_of_america:
    # Modifying Data in List
    state=state+"_deepu"
    print(state)
