def uses_only(word, letters):
  for i in word:
      if i not in letters:
        return False
    return True
  for i in letters :
      if i not in word:
        return False
  return True
def uses_all(word, letters):
    for i in letters :
      if i not in word:
        return False
  return True

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))