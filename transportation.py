import random
statements=[
    "I would like to ride a steam engine.",
    "I like how efficient trains are.",
    "I like the convinience of bikes and scooters.",
    "I would like to live in an area with well developed train infistructure.",
]
random.shuffle(statements)
for x in range(len(statements)):
    print (f"Statement {x+1}: {statements[x]}")

