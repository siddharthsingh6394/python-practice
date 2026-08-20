# find duplicate character.
s="programming"
for i in s:
    if s.count(i)>1:
        print(i)