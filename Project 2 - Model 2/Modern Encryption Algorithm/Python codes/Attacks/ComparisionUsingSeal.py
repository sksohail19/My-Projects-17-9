# prompt: write a code to compare the level of security of two ciphertexts

from seal import *
from seal.util import *

# Create SEALContext
parms = EncryptionParameters(scheme_type.BFV)
parms.poly_modulus_degree = 4096
parms.coeff_modulus = CoeffModulus.BFVDefault(parms.poly_modulus_degree)
context = SEALContext(parms)

# Generate keys
keygen = KeyGenerator(context)
public_key = keygen.public_key()
secret_key = keygen.secret_key()
relin_keys = keygen.relin_keys()

# Create two ciphertexts
encryptor = Encryptor(context, public_key)
evaluator = Evaluator(context)
decryptor = Decryptor(context, secret_key)

plaintext1 = Plaintext()
plaintext2 = Plaintext()
plaintext1.set_int(12345)
plaintext2.set_int(54321)

ciphertext1 = Ciphertext()
ciphertext2 = Ciphertext()
encryptor.encrypt(plaintext1, ciphertext1)
encryptor.encrypt(plaintext2, ciphertext2)

# Compare the level of security of the two ciphertexts
security_level1 = ciphertext1.security_level()
security_level2 = ciphertext2.security_level()

if security_level1 == security_level2:
  print("The two ciphertexts have the same level of security.")
elif security_level1 > security_level2:
  print("Ciphertext1 has a higher level of security than Ciphertext2.")
else:
  print("Ciphertext2 has a higher level of security than Ciphertext1.")
