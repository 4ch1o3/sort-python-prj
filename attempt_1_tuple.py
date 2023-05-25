from time import time

# Read names and scores
# using with phrase to close files automatically
with open("./sample-data/English.txt", 'r') as f :
    eng_data = [line.split() for line in f]

with open("./sample-data/Korean.txt", 'r') as f :
    kor_data = [line.split() for line in f]

with open("./sample-data/Math.txt", 'r') as f :
    math_data = [line.split() for line in f]

# don't need names in kor, math.
kor_scores = []
math_scores = []
eng_scores = [line[1] for line in eng_data ]

# runtime
start = time()

# get names from Englist.txt
names = [name[0] for name in eng_data]
name_order = tuple(names) # change list to tuple to make unchangeable

# get kor_scores and math_scores with the order of English.txt
for name in name_order :
    i = 0
    while name != kor_data[i][0] :
        i += 1
    kor_scores.append(kor_data[i][1])

for name in name_order :
    i = 0
    while name != math_data[i][0] :
        i += 1
    math_scores.append(math_data[i][1])
# calculate avg score and print
i = 0
for name in name_order :
    avg = (int(eng_scores[i]) + int(kor_scores[i]) + int(math_scores[i]))/3
    i += 1
    # print(name, avg)

end = time()
runtime = end - start
print("Elapsed Time : ", runtime, " seconds")
