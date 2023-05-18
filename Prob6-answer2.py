from time import time

f = open("./sample-data/English.txt", 'r')
lines_eng = f.readlines()
f.close()

f = open("./sample-data/Korean.txt", 'r')
lines_kor = f.readlines()
f.close()

f = open("./sample-data/Math.txt", 'r')
lines_math = f.readlines()
f.close()

start = time()
sorted_list = []
for idx_e in range(1, 1000):
    temp = lines_eng[idx_e].split()
    eng_name = temp[0]
    eng_score = temp[1]

    for idx_k in range(1, 1000):
        temp = lines_kor[idx_k].split()
        kor_name = temp[0]
        kor_score = temp[1]


        for idx_m in range(1, 1000):
            

            temp = lines_kor[idx_k].split()
            kor_name = temp[0]
            kor_score = temp[1]

            temp = lines_math[idx_m].split()
            math_name = temp[0]
            math_score = temp[1]

            if(eng_name == kor_name == math_name) :
                sorted_list.append([eng_name, eng_score, kor_score, math_score])

end = time()
print(end - start)




# sorted_list = [None] * 1000