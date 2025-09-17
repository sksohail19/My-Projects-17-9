# prompt: write a code to perform frequency analysis on different ciphertexts and result should be in same gui graphs

import string
import matplotlib.pyplot as plt
def frequency_analysis(ciphertext):
  alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
  frequencies = [0] * len(alphabet)
  for char in ciphertext:
    if char in alphabet:
      index = alphabet.index(char)
      frequencies[index] += 1
  return frequencies

def plot_frequencies(frequencies):
  plt.bar(range(len(frequencies)), frequencies)
  plt.xlabel("Character")
  plt.ylabel("Frequency")
  plt.show()

ciphertext1 = "75 E3 59 19 1B F1 53 AB 0D 3A 8D 0F A3 93 9E AD"
ciphertext2 = "55 32 46 73 64 47 56 6B 58 31 39 75 32 61 66 48 67 72 54 6B 73 70 4D 6C 45 79 55 56 54 73 71 78 6E 77 49 42 6B 6A 55 65 37 41 73 3D"

frequencies1 = frequency_analysis(ciphertext1)
frequencies2 = frequency_analysis(ciphertext2)

# Create a figure with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2)

# Plot the frequencies for each ciphertext on a separate subplot
ax1.bar(range(len(frequencies1)), frequencies1)
ax1.set_xlabel("Character")
ax1.set_ylabel("Frequency")
ax1.set_title("Proposed algorithm")

ax2.bar(range(len(frequencies2)), frequencies2)
ax2.set_xlabel("Character")
ax2.set_ylabel("Frequency")
ax2.set_title("AES Algorithm")

# Show the figure
plt.show()
