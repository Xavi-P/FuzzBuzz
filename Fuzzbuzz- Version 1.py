number=0
fizz=3
buzz=5
want=int(input("what number would you like to play up to?:"))
def dividefizzbuzz(number,fizz,buzz,want):
  while number<want:
    number+=1
    if number%fizz==0 and number%buzz==0:
      print("fizzbuzz")
    elif number%fizz==0:
      print("fizz")
    elif number%buzz==0:
      print("buzz")
    else:
      print(number)

dividefizzbuzz(number,fizz,buzz,want)

  
