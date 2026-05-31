word= "programing"
vowel = "aeiouAEIOU"
count=0
for letter in word:
    if letter in vowel:
        count+=1
print("Number of vowels :" ,count)        