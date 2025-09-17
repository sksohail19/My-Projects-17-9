# prompt: write a code to perform chosen plaintext attack on two different ciphertexts and produce the output in gui graphs

import string
import matplotlib.pyplot as plt


def brute_force(ciphertext):
  alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
  key_list = []
  plaintext_list = []
  for i in range(len(alphabet)):
    for j in range(len(alphabet)):
      for k in range(len(alphabet)):
        key = alphabet[i] + alphabet[j] + alphabet[k]
        plaintext = ""
        for char in ciphertext:
          if char in alphabet:
            index = alphabet.index(char)
            index = (index - alphabet.index(key[0])) % len(alphabet)
            index = (index - alphabet.index(key[1])) % len(alphabet)
            index = (index - alphabet.index(key[2])) % len(alphabet)
            plaintext += alphabet[index]
          else:
            plaintext += char
        key_list.append(key)
        plaintext_list.append(plaintext)
  return key_list, plaintext_list

def plot_differences(key_list1, plaintext_list1, key_list2, plaintext_list2):
  differences = []
  for i in range(len(key_list1)):
    for j in range(len(key_list2)):
      if key_list1[i] == key_list2[j]:
        differences.append(plaintext_list1[i] != plaintext_list2[j])
  plt.plot(differences)
  plt.xlabel("Key Index")
  plt.ylabel("Difference")
  plt.show()

ciphertext1 = "75 E3 59 19 1B F1 53 AB 0D 3A 8D 0F A3 93 9E AD"
ciphertext2 = "55 32 46 73 64 47 56 6B 58 31 39 75 32 61 66 48 67 72 54 6B 73 70 4D 6C 45 79 55 56 54 73 71 78 6E 77 49 42 6B 6A 55 65 37 41 73 3D"

key_list1, plaintext_list1 = brute_force(ciphertext1)
key_list2, plaintext_list2 = brute_force(ciphertext2)

plot_differences(key_list1, plaintext_list1, key_list2, plaintext_list2)

