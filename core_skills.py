import random
# rand_list =

# list_comprehension_below_10 =

# list_comprehension_below_10 =

Create a list of 10 random numbers between 1 and 20.
Filter Numbers Below 10 (List Comprehension)
Filter Numbers Below 10 (Using filter)


random_numbers = [random.int(1,20) for _ in range(10)]
filtered_numbers = [i for i in random_numbers] if i < 10 else None]

