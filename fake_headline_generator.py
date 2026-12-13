# 1- import the random module
import random
# 2- create subjects
subject = [
    "Shahrukh khan",
    "Virat kohli",
    "Nirmala sitaraman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Prime Ministed Modi",
    "Auto Rickshaw Driver from Delhi"
    ]

actions = [
    "Launches",
    "Cancels"
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "At Red Fort",
    "in MUmbai local train",
    "a plate of samosas",
    "inside the parliament",
    "at ganga ghat",
    "during IPL match",
     "at india gate"

]
# 3- start the headline generator loop
while True:
    subject = random.choice(subject)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

    #print goodbye message
    print("\nThanks for usnig the Fake News Headline Generator. Have a fun day!")