print("The character pattern using the ascii value is: ")
asciiValue = 65 

for i in range(0, 5): 
    for j in range(0, i + 1):
        alphabate = chr(asciiValue)
        print(alphabate, end=' ') 
        asciiValue += 1
    print()