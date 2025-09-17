import tkinter as tk
import math

def calculate_entropy(text):
    frequency = {}
    for char in text:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    
    entropy = 0
    total_chars = len(text)
    for count in frequency.values():
        probability = count / total_chars
        entropy -= probability * math.log2(probability)
    
    return entropy

def compare_ciphertext_security():
    ciphertext1 = entry_ciphertext1.get()
    ciphertext2 = entry_ciphertext2.get()
    
    length1 = len(ciphertext1)
    length2 = len(ciphertext2)
    
    entropy1 = calculate_entropy(ciphertext1)
    entropy2 = calculate_entropy(ciphertext2)
    
    result_text = f"Proposed algorithm length: {length1}\n"
    result_text += f"AES algorithm length: {length2}\n"
    result_text += f"Entropy of Proposed algorithm: {entropy1:.2f}\n"
    result_text += f"Entropy of AES algorithm: {entropy2:.2f}\n\n"
    
    if length1 == length2:
        result_text += "Both ciphertexts have the same length.\n"
    elif length1 < length2:
        result_text += "Ciphertext 1 is shorter, which might indicate weaker encryption.\n"
    else:
        result_text += "Ciphertext 2 is shorter, which might indicate weaker encryption.\n"
    
    if entropy1 == entropy2:
        result_text += "Both ciphertexts have the same entropy.\n"
    elif entropy1 < entropy2:
        result_text += "Ciphertext 1 has lower entropy, which might indicate less randomness and potentially weaker encryption.\n"
    else:
        result_text += "Ciphertext 2 has lower entropy, which might indicate less randomness and potentially weaker encryption.\n"
    
    label_result.config(text=result_text)

# Create the GUI window
window = tk.Tk()
window.title("Ciphertext Security Comparison")

# Create input fields for the ciphertexts
label_ciphertext1 = tk.Label(window, text="Enter Ciphertext 1:")
label_ciphertext1.grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_ciphertext1 = tk.Entry(window, width=50)
entry_ciphertext1.grid(row=0, column=1, padx=5, pady=5)

label_ciphertext2 = tk.Label(window, text="Enter Ciphertext 2:")
label_ciphertext2.grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_ciphertext2 = tk.Entry(window, width=50)
entry_ciphertext2.grid(row=1, column=1, padx=5, pady=5)

# Create a button to trigger the comparison
button_compare = tk.Button(window, text="Compare", command=compare_ciphertext_security)
button_compare.grid(row=2, column=0, columnspan=2, pady=10)

# Create a label to display the comparison results
label_result = tk.Label(window, text="", justify="left")
label_result.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

# Run the GUI
window.mainloop()
