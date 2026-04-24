limit = int(input("Enter the Limit:= "))
i = 1
while i< limit:
 if i % 5 == 0 or i % 7 == 0:
  print(i, end='')
  i += 1