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
    return -1


with open("./sample-data/English.txt", 'r') as f :
    eng_data = [line.split() for line in f]

with open("./sample-data/Korean.txt", 'r') as f :
    kor_data = [line.split() for line in f]

with open("./sample-data/Math.txt", 'r') as f :
    math_data = [line.split() for line in f]

start = time()

eng_names = [line[0] for line in eng_data]
eng_scores = [line[1] for line in eng_data]

sorted_kor = sorted(kor_data, key=str)
sorted_math = sorted(math_data, key=str)

# sorted list of names of kor_data == math_data
sorted_kor_names = [line[0] for line in sorted_kor]

sorted_kor_scores = [line[1] for line in sorted_kor]
sorted_math_scores = [line[1] for line in sorted_math]

sorted_idx = []
for name in eng_names :
    sorted_idx.append(binarySearch(sorted_kor_names, name, 0, len(sorted_kor_names)-1))

# eng_names[0] == sorted_kor_names[sorted_idx[0]]
for i in range(0, len(eng_data)) :
    avg = (int(sorted_kor_scores[sorted_idx[i]]) + int(sorted_math_scores[sorted_idx[i]]) + int(eng_scores[i])) / 3
    print(eng_names[i], avg)

end = time()
elapsed = end - start
print("Elapsed time : ", elapsed, " seconds")