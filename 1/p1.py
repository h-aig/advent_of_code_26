# list comprehension the txt file; strip spaces + convert to int
with open('input.txt', 'r') as file: nums = [int(line.strip()) for line in file]
most_common = [0, 0, 0]
most_common_multiplied:int

for i in range (0, 3):

    # make set of list (duplicated elements are deleted), find highest count of occurences using max
    most_common[i] = max(set(nums), key=nums.count)

    if i != 2: # list comp. check for match, reconstruct w/o target, loop again. only do if it's not the last loop
        nums = [j for j in nums if j != most_common[i]]

print(most_common[0]*most_common[1]*most_common[2])
