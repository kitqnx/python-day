import random
head = 1 
tails = 2 
tosses = 10
def toss_coin():
    if random.randint(head, tails) == head:
        print("Head")
    else:
        print("Tail")
toss_coin()
