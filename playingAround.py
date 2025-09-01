
print("playing around")
i = 0
while i < 40:
    i = i +1
    print (i)
if i > 39:
    print("done adding")
rows = 10
cols = 5
for i in range(cols):
    for j in range(rows):
        print("*", end="")
    print()
for i in range(rows):
    for j in range(cols):
        if i == 0 or i == rows -1  or j == 1 or j == cols -1 :
            print("*", end= "")
        else:
            print(" ", end="")
        
    print()
    quit                                                                                                                                                                                                                                                                                