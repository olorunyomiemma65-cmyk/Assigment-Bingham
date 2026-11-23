import statistics
number_of_list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21]

total = sum(number_of_list)
average = statistics.mean(number_of_list)
median = statistics.median(number_of_list)
mode = statistics.mode(number_of_list)

print(f"sum:{total}")
print(f"Average:{average}")
print(f"Median:{median}")
print(f"mode:{mode}")