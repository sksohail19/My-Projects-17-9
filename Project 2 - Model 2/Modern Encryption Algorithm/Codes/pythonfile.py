def text_to_hex(plain_text): 
    hex_code = ''.join([hex(ord(char))[2:].zfill(2) for char in plain_text]) 
    return hex_code 

def arrange_text_to_matrix(hex_code):
    plaintext_matrix = [['00' for _ in range(4)] for _ in range(4)]
    hex_list = [hex_code[i:i+2] for i in range(0, len(hex_code), 2)]  # Split the hex code into pairs of characters
    for i in range(4):
        for j in range(4):
            if hex_list:
                plaintext_matrix[i][j] = hex_list.pop(0)  # Fill the matrix with hex values from the list
    return plaintext_matrix

def substitution_box(matrix):
    for i in range(4):
        for j in range(4):
            matrix[i][j] = Sbox.get(matrix[i][j], '00')  # Replace each value by looking up the S-box
    return matrix

def twos_complement_box(matrix):
    # Perform 2's complement operation here
    return matrix

def function_box(matrix):
    # Perform function operation here
    return matrix

def xor_operation_box(matrix):
    # Perform XOR operation here
    return matrix

def shift_operation_box(matrix):
    # Perform shift operation here
    return matrix

def apply_operations(matrix):
    matrix = substitution_box(matrix)
    matrix = twos_complement_box(matrix)
    matrix = function_box(matrix)
    matrix = xor_operation_box(matrix)
    matrix = shift_operation_box(matrix)
    return matrix

def matrix_to_string(matrix):
    return ''.join([''.join(row) for row in matrix])

Sbox = {
    "00": "63", "10": "7C", "20": "77", "30": "7B", "40": "F2", "50": "6B", "60": "6F", "70": "C5",
    "80": "30", "90": "01", "A0": "67", "B0": "2B", "C0": "FE", "D0": "D7", "E0": "AB", "F0": "76",
    "01": "CA", "11": "82", "21": "C9", "31": "7D", "41": "FA", "51": "59", "61": "47", "71": "F0",
    "81": "AD", "91": "D4", "A1": "A2", "B1": "AF", "C1": "9C", "D1": "A4", "E1": "72", "F1": "C0",
    "02": "B7", "12": "FD", "22": "93", "32": "26", "42": "36", "52": "3F", "62": "F7", "72": "CC",
    "82": "34", "92": "A5", "A2": "E5", "B2": "F1", "C2": "71", "D2": "D8", "E2": "31", "F2": "15",
    "03": "04", "13": "C7", "23": "23", "33": "C3", "43": "18", "53": "96", "63": "05", "73": "9A",
    "83": "07", "93": "12", "A3": "80", "B3": "E2", "C3": "EB", "D3": "27", "E3": "B2", "F3": "75",
    "04": "09", "14": "83", "24": "2C", "34": "1A", "44": "1B", "54": "6E", "64": "5A", "74": "A0",
    "84": "52", "94": "3B", "A4": "D6", "B4": "B3", "C4": "29", "D4": "E3", "E4": "2F", "F4": "84",
    "05": "53", "15": "D1", "25": "00", "35": "ED", "45": "20", "55": "FC", "65": "B1", "75": "5B",
    "85": "6A", "95": "CB", "A5": "BE", "B5": "39", "C5": "4A", "D5": "4C", "E5": "58", "F5": "CF",
    "06": "D0", "16": "EF", "26": "AA", "36": "FB", "46": "43", "56": "4D", "66": "33", "76": "85",
    "86": "45", "96": "F9", "A6": "02", "B6": "7F", "C6": "50", "D6": "3C", "E6": "9F", "F6": "A8",
    "07": "51", "17": "A3", "27": "40", "37": "8F", "47": "92", "57": "9D", "67": "38", "77": "F5",
    "87": "BC", "97": "B6", "A7": "DA", "B7": "21", "C7": "10", "D7": "FF", "E7": "F3", "F7": "D2",
    "08": "CD", "18": "0C", "28": "13", "38": "EC", "48": "5F", "58": "97", "68": "44", "78": "17",
    "88": "C4", "98": "A7", "A8": "7E", "B8": "3D", "C8": "64", "D8": "5D", "E8": "19", "F8": "73",
    "09": "60", "19": "81", "29": "4F", "39": "DC", "49": "22", "59": "2A", "69": "90", "79": "88",
    "89": "46", "99": "EE", "A9": "B8", "B9": "14", "C9": "DE", "D9": "5E", "E9": "0B", "F9": "DB",
    "0A": "E0", "1A": "32", "2A": "3A", "3A": "0A", "4A": "49", "5A": "06", "6A": "24", "7A": "5C",
    "8A": "C2", "9A": "D3", "AA": "AC", "BA": "62", "CA": "91", "DA": "95", "EA": "E4", "FA": "79",
    "0B": "E7", "1B": "C8", "2B": "37", "3B": "6D", "4B": "8D", "5B": "D5", "6B": "4E", "7B": "A9",
    "8B": "6C", "9B": "56", "AB": "F4", "BB": "EA", "CB": "65", "DB": "7A", "EB": "AE", "FB": "08",
    "0C": "BA", "1C": "78", "2C": "25", "3C": "2E", "4C": "1C", "5C": "A6", "6C": "B4", "7C": "C6",
    "8C": "E8", "9C": "DD", "AC": "74", "BC": "1F", "CC": "4B", "DC": "BD", "EC": "8B", "FC": "8A",
    "0D": "70", "1D": "3E", "2D": "B5", "3D": "66", "4D": "48", "5D": "03", "6D": "F6", "7D": "0E",
    "8D": "61", "9D": "35", "AD": "57", "BD": "B9", "CD": "86", "DD": "C1", "ED": "1D", "FD": "9E",
    "0E": "E1", "1E": "F8", "2E": "98", "3E": "11", "4E": "69", "5E": "D9", "6E": "8E", "7E": "94",
    "8E": "9B", "9E": "1E", "AE": "87", "BE": "E9", "CE": "CE", "DE": "55", "EE": "28", "FE": "DF",
    "0F": "8C", "1F": "A1", "2F": "89", "3F": "0D", "4F": "BF", "5F": "E6", "6F": "42", "7F": "68",
    "8F": "41", "9F": "99", "AF": "2D", "BF": "0F", "CF": "B0", "DF": "54", "EF": "BB", "FF": "16"
}

plaintext = input("Enter the plaintext: ")
hex_code = text_to_hex(plaintext) 
print("Plaintext:", plaintext) 
print("Hexadecimal code:", hex_code)

plaintext_matrix = arrange_text_to_matrix(hex_code)
print("Plaintext Matrix:")
for row in plaintext_matrix:
    print(row)

result_text = ""
for _ in range(len(plaintext) // 16):  # Repeat until the text in the string gets complete
    plaintext_matrix = apply_operations(plaintext_matrix)
    result_text += matrix_to_string(plaintext_matrix)

print("Resulting Text:")
print(result_text)
