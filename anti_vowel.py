def anti_vowel(text):
  result = ""
  vowel=["a","e","i","o","u"]
  for i in text:
    if i.lower() not in vowel:
      result = result + i


    
  return result

print(anti_vowel("HELLO"))