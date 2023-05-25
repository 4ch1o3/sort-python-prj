from time import time

# returns index of the target
def binarySearch(list: list, target: str, first: int, last: int) :
    while first <= last :
        mid = (first + last) // 2

        if list[mid] == target :
            return mid
        elif list[mid] > target :
            last = mid - 1
        else :
            first = mid + 1
    return -1 # if not found


with open("./sample-data/English.txt", 'r') as f :
    eng_data = [line.split() for line in f]

with open("./sample-data/Korean.txt", 'r') as f :
    kor_data = [line.split() for line in f]

with open("./sample-data/Math.txt", 'r') as f :
    math_data = [line.split() for line in f]

# runtime
start = time()

eng_names = [line[0] for line in eng_data]
eng_scores = [line[1] for line in eng_data]

sorted_kor = sorted(kor_data, key=str)
sorted_math = sorted(math_data, key=str)

# sorted list of names of kor_data == math_data
sorted_kor_names = [line[0] for line in sorted_kor]

sorted_kor_scores = [line[1] for line in sorted_kor]
sorted_math_scores = [line[1] for line in sorted_math]

sorted_idx = [] # store where ith eng_name is in the sorted list
for name in eng_names :
    sorted_idx.append(binarySearch(sorted_kor_names, name, 0, len(sorted_kor_names)-1))

i = 0
for name in eng_names :
    avg = (int(eng_scores[i]) + int(sorted_kor_scores[sorted_idx[i]]) + int(sorted_math_scores[sorted_idx[i]]))/3
    i += 1
    print(name, avg)

end = time()

elapsed = end - start
print("Elapsed time : ", elapsed, " seconds")