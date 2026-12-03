import random

desired_outcome ="heads"
num_occurances = 3

total_tosses = 0
occurances = 0

while occurances < num_occurances:
    
    toss_result = random.choice(["heads", "tails"])
    total_tosses += 1
    
    if toss_result == desired_outcome:
        occurances += 1
        
print("Total tossses:", total_tosses)
print(desired_outcome, "occurred", num_occurances, "times.")