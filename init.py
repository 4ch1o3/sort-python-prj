from time import time

# Read English scores
with open("./sample-data/English.txt", 'r') as f :
    eng_scores = [line.split() for line in f]

with open("./sample-data/Korean.txt", 'r') as f :
    kor_scores = [line.split() for line in f]

with open("./sample-data/Math.txt", 'r') as f :
    math_scores = [line.split() for line in f]

sorted_list = []


start = time()
for lines_eng in range(0, len(eng_scores)) :
    temp = [lines_eng.split()]
    eng_name = temp[0]
    eng_score = temp[1]
    
end = time()
runtime = start - end
