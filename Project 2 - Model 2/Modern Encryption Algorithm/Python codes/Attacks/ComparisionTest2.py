import tkinter as tk
from tkinter import ttk
import math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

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
    
    entropy1 = calculate_entropy(ciphertext1)
    entropy2 = calculate_entropy(ciphertext2)
    
    # Update the result label
    result_text = f"Entropy of Proposed Algorithm: {entropy1:.2f}\n"
    result_text += f"Entropy of AES algorithm: {entropy2:.2f}\n\n"
    
    if entropy1 == entropy2:
        result_text += "Both ciphertexts have the same entropy.\n"
    elif entropy1 < entropy2:
        result_text += "Ciphertext 1 has lower entropy, which might indicate less randomness and potentially weaker encryption.\n"
    else:
        result_text += "Ciphertext 2 has lower entropy, which might indicate less randomness and potentially weaker encryption.\n"
    
    label_result.config(text=result_text)
    
    # Update the bar chart
    plt.clf()
    x_labels = ["Proposed Algorithm", "AES Algorithm"]
    entropies = [entropy1, entropy2]
    plt.bar(x_labels, entropies, color=['blue', 'green'])
    plt.xlabel('Ciphertexts')
    plt.ylabel('Entropy')
    plt.title('Comparison of Ciphertext Entropy')
    canvas.draw()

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

# Create a figure and canvas for the bar chart
fig, ax = plt.subplots(figsize=(6, 4))
canvas = FigureCanvasTkAgg(fig, master=window)
canvas.get_tk_widget().grid(row=4, column=0, columnspan=2, padx=5, pady=5)

# Run the GUI
window.mainloop()
