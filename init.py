from time import time

f = open("./sample-data/Korean.txt")
lines_kor = f.readlines()
f.close()

f = open("./sample-data/Math.txt")
lines_mat = f.readlines()
f.close()

f = open("./sample-data/English.txt")
lines_eng = f.readlines()
f.close()

start = time()

end = time()
runtime = start - end
