import random
import string
chars = " "+ string.punctuation + string. digits + string.ascii_letters
chars = list(chars)
key =  chars.copy()

random.shuffle(key)

#print(f" chars : {chars}")
#print(f"keys : {key}")

#encrypt

plain_text = input("Enter a message to encrypt : ")
cipher_text = ""

for x in plain_text:
  index = chars.index(x)
  cipher_text += key[index]
print(f"original message : {plain_text}")
print(f"encrypted message :{cipher_text}")

# decryption

cipher_text =input("Enter a message to decrypt: ")
plain_text = ""

for x in cipher_text:
  index = key.index(x)
  plain_text += chars[index]
  
print(f"encrypted message :{cipher_text}")
  
print(f"original message : {plain_text}")