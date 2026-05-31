numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]
for number in numbers:
  # Check if the number is prime.
  is_prime = True
  for i in range(2, number):
    if number % i == 0:
        is_prime = False
        break
  # If the number is prime, print it.
  if is_prime:
    print(number)