alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()


def encrypt(text,shift):
  encrypt_code = ""
  for letter in text:
    if letter in alphabet:
      index = alphabet.index(letter)
      total_shift = index + shift
      if total_shift > 25:
        total_shift %= 26
        encrypt_code += alphabet[total_shift]
      else:
        encrypt_code += alphabet[total_shift]
    else:
      encrypt_code += letter
  print(f"The encoded message is:{encrypt_code}")


def decrypt(text,shift):
  decrypt_code = ""
  for letter in text:
    if letter in alphabet:
      index = alphabet.index(letter)
      index = index - shift
      if index < 0:
        index %= 26
        decrypt_code += alphabet[index]
      else:
        decrypt_code += alphabet[index]
    else:
      decrypt_code += letter
  print(f"The decoded code is:{decrypt_code}")

def caesar():
  if direction == "encode":
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    encrypt(text = text,shift = shift)
  else:
    text = input("Enter the encoded message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    decrypt(shift = shift,text = text)
caesar()
