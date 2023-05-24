from time import time

def binarySearch(list, target, first, last) :
    while first <= last :
        mid = (first + last) // 2

        if list[mid] == target :
            return mid
        elif list[mid] > target :
            last = mid - 1
        else : # list[mid] < target
            first = mid + 1

# Read names and scores
# using with phrase to close files automatically
with open("./sample-data/English.txt", 'r') as f :
    eng_data = [line.split() for line in f]

with open("./sample-data/Korean.txt", 'r') as f :
    kor_data = [line.split() for line in f]

with open("./sample-data/Math.txt", 'r') as f :
    math_data = [line.split() for line in f]

start = time()

eng_names = [line[0] for line in eng_data]
eng_scores = [line[1] for line in eng_data]

# sort with names
sorted_kor = sorted(kor_data, key=str)
sorted_math = sorted(math_data, key=str)

sorted_kor_names = [line[0] for line in sorted_kor]
sorted_kor_scores = [line[1] for line in sorted_kor]

sorted_math_names = [line[0] for line in sorted_math]
sorted_kor_scores = [line[1] for line in sorted_math]

# binary search를 통해서 english name이 몇 번째에 들어있는지 알아냄
# 

# for i in range(1, len(eng_names)):
#     # Calculate avg score searching by index
    
#     pass

end = time()

elapsed_time = end - start
print(elapsed_time)