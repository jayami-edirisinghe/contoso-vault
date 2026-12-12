
ALPHABET_SIZE:int = 26



def shift_char(character:str,key:int) -> str:  #key:int -25 to 25
    if"A"<=character<="Z":
        shifted:int = ord(character)+key

        if shifted> ord("Z"):
            shifted-=ALPHABET_SIZE

        elif shifted<ord("A"):
            shifted+=ALPHABET_SIZE

        return chr(shifted)

    elif"a"<=character<="z":
        shifted:int = ord(character)+key

        if shifted>ord("z"):
            shifted-=ALPHABET_SIZE

        elif shifted<ord("a"):
            shifted+=ALPHABET_SIZE

        return chr(shifted)
    
    else:
        return character


def encrypt(message:str,key:int)-> str:
    ciphertext:str =""

    for character in message:
      ciphertext += shift_char(character,key)

    return ciphertext

def decrypt(ciphertext:str ,key:int)-> str:
    plaintext:str = encrypt(ciphertext,-key)

    return plaintext

message: str = input("Message: ")   
key: int = int(input("Key: "))

ciphertext:str = encrypt(message,key)
print("Ciphertext:",ciphertext)

plaintext:str = decrypt(ciphertext,key)
print("Plaintext:", plaintext)

assert plaintext == message

# #test 1
# print(shift_char("A", 3))

# #test 2
# print(shift_char("z", 1))

# #test 3
# print(shift_char("Y", 25))

# #test 4
# print(shift_char("c", -3))

# #test 5
# print(shift_char("7", 5))

# #test 6
# print(shift_char(" ", 3))

# #test 7
# print(encrypt("Meet at Contoso HQ!", 3))

# #test 8
# print(encrypt("Contoso HQ", 25))

# #test 9
# print(encrypt("Contoso HQ", 0))

# #test 10
# print(decrypt("Phhw dw Frqwrvr KT!", 3))

# #test 11
# print(decrypt("Ydaqz ynmd 42, qnnl 7.", 25))










