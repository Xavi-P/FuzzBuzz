number=0
fizz=3
buzz=5
fizztally=0
buzztally=0
fizzbuzztally=0
want=int(input("what number would you like to play up to?:"))
def dividefizzbuzz(number,fizz,buzz,want,fizztally,buzztally,fizzbuzztally):
  while number<want:
    number+=1
    if number%fizz==0 and number%buzz==0:
      print("Fizzbuzz")
      fizzbuzztally+=1
    elif number%fizz==0:
      print("Fizz")
      fizztally+=1
    elif number%buzz==0:
      print("Buzz")
      buzztally+=1
    else:
      print(number)
  print("fizz amount: %d " % fizztally)
  print("buzz amount: %d " % buzztally)
  print("fizzbuzz amount: %d " % fizzbuzztally)
dividefizzbuzz(number,fizz,buzz,want,fizztally,buzztally,fizzbuzztally)
