from time import time

# Read names and scores
# using with phrase to close files automatically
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

kor_names = [line[0] for line in kor_data]
kor_scores = [line[1] for line in kor_data]

math_names = [line[0] for line in math_data]
math_scores = [line[1] for line in math_data]

# find index of the names
for name in eng_names:
    eng_index = eng_names.index(name)
    kor_index = kor_names.index(name)
    math_index = math_names.index(name)

    # Calculate avg score searching by index
    avg = (int(eng_scores[eng_index]) + int(kor_scores[kor_index]) + int(math_scores[math_index])) / 3
    print(name, avg)

end = time()
runtime = end - start
print("Elapsed Time : ", runtime, " seconds")
