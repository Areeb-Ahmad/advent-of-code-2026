from collections import defaultdict

with open("inputFiles/input1.txt", "r") as inputFile:
    inputFileLines = inputFile.readlines()
    parsedInput = [int(line.strip()) for line in inputFileLines]


def solution(parsedInput, mostCommon=True):
    """
    Solution:
    (1) Create a dictionary  where each unique ID's are keys and their frequency count is saved as values.
    (2) Create a reverse lookup dicitonary (using Python's defaultdict) such that it returns all keys with the same values.
    (3) Sort the Multiply all of these and print the result.

    Task 1: Find the product of the three most common ID's.
    Task 2: Find the product of the three least common ID's

    """

    # Create a set of all unique ID's
    uniqueIDs = set(parsedInput)


    frequencyDict = {}    

    # Loop over all unique ID's and assign an initial frequency of zero (avoiding the problem of counting twice in the next loop)
    for id in uniqueIDs:
        frequencyDict[id] = 0

    # Loop over all ID's in the file and update the frequency. 
    for id in parsedInput:
        frequencyDict[id] += 1

    # Create a inverted dictionary using defaultdict, so that the value can be used to lookup the corresponding key. 
    invertedDictionary = defaultdict(list)
    for key, val in frequencyDict.items():
        invertedDictionary[val].append(key)

    # Sort the most/leastfrequent key
    frequencyCounts = sorted(frequencyDict.values(), reverse=mostCommon)

    # Get the most/least frequent key and save the result in a set to avoid duplicates.
    threeFrequent = frequencyCounts[0:3]
    keys = set()
    for val in threeFrequent:
        res_keys = invertedDictionary[val]
        for key in res_keys:
            keys.add(int(key))
    print(keys)

    # Calculate the product and return the result
    result = 1

    for _ in keys:
        result *= _
    return result


# Find the most common. 
# Result: {497, 698, 689}
# 239018234
print(solution(parsedInput))
# Find the least common. 
# Result: {968, 401, 351}
# 136246968
print(solution(parsedInput, mostCommon=False))