import numpy as np

class EncryptionProcess:
    @staticmethod
    def hex_to_int(hex_val):
        """Convert hexadecimal string to integer."""
        return int(hex_val, 16)

    @staticmethod
    def int_to_hex(n):
        """Convert integer to hexadecimal string."""
        return format(n, 'x')

    @staticmethod
    def to_binary(n, bits=8):
        """Convert an integer to a binary string with the specified number of bits."""
        return format(n if n >= 0 else (1 << bits) + n, '0{}b'.format(bits))

    @staticmethod
    def invert_bits(b):
        """Invert the bits in a binary string."""
        return ''.join('1' if bit == '0' else '0' for bit in b)

    @staticmethod
    def add_one(b):
        """Add one to a binary string."""
        n = int(b, 2)
        n += 1
        return format(n, '0{}b'.format(len(b)))

    @staticmethod
    def transformation_matrix(matrix):
        rows, cols = matrix.shape
        result = np.empty((rows, cols), dtype=str)

        for i in range(rows):
            for j in range(cols):
                hex_val = matrix[i][j]
                binary_rep = bin(int(hex_val, 16))[2:].zfill(8)  # Convert hex to binary, assuming 8-bit hex values
                inverted = EncryptionProcess.invert_bits(binary_rep)
                two_comp = EncryptionProcess.add_one(inverted)
                result[i][j] = hex(int(two_comp, 2))[2:]  # Convert binary back to hex

        return result

    @staticmethod
    def string_to_hex(s):
        hex_string = ''.join(format(ord(char), '02x') for char in s)
        return hex_string

    @staticmethod
    def permutation_matrix(matrix):
        matrix = np.roll(matrix, -1, axis=0)
        matrix = np.roll(matrix, 1, axis=1)
        matrix = np.roll(matrix, -1, axis=0)
        return matrix

    @staticmethod
    def substitution_matrix(matrix):
        # Placeholder for substitution logic
        return matrix

    @staticmethod
    def function_box(i, IK, salt, info, L, matrix, output_key):
        # Placeholder for function box logic
        return matrix

    def __init__(self):
        text = input("Enter your text: ")
        IK = input("Enter your secret message: ")
        salt = input("Enter your salt message: ")
        L = 4  # 128-bit key length
        info = "OutputKey_"
        text = self.string_to_hex(text)
        print(f"Hexadecimal representation: {text}")

        k = 0
        string = ""
        output_keys = [IK] * 4  # Placeholder for actual key derivation logic

        while k < len(text):
            mat = np.full((4, 4), '00', dtype=str)  # Initialize matrix with '00' to avoid empty strings
            for i in range(4):
                for j in range(4):
                    if k < len(text):
                        # Take two hex digits at a time to form one byte (8 bits)
                        if k + 1 < len(text):
                            hex_value = text[k:k+2]
                            mat[i][j] = hex_value
                            k += 2
                        else:
                            mat[i][j] = text[k] + '0'
                            k += 1

            # Perform operations on the matrix
            matrix = mat
            for i in range(4):
                matrix = self.substitution_matrix(matrix)
                matrix = self.transformation_matrix(matrix)
                matrix = self.function_box(i, IK, salt, info, L, matrix, output_keys[i])
                matrix = self.permutation_matrix(matrix)

            for i in range(4):
                for j in range(4):
                    string += matrix[i][j]  # Add each hex value back to the string

        print(f"Processed hex string: {string}")

class DecryptionProcess:
    def __init__(self):
        text = input("Enter your ciphertext: ")
        IK = input("Enter your secret message: ")
        salt = input("Enter your salt message: ")
        L = 4  # 128-bit key length
        info = "OutputKey_"

if __name__ == "__main__":
    choice = input("What operation would you like to perform\n 1. Encryption\n 2. Decryption\n 3. Quit\n")
    while choice != '3':
        if choice == '1':
            EncryptionProcess()
        elif choice == '2':
            DecryptionProcess()
        choice = input("What operation would you like to perform\n 1. Encryption\n 2. Decryption\n 3. Quit\n")
