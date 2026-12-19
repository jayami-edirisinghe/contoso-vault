ALPHABET_SIZE:int = 26

def shift_char(character:str,key:int)->str:
    if not character.isalpha():
        return character

    if character.isupper():
        position:int = ord(character) - ord("A")
        shifted_position: int = (position + key) % ALPHABET_SIZE
        shifted_character:str= chr(shifted_position + ord("A"))

    else:
        position:int = ord(character) - ord("a")
        shifted_position:int = (position + key)% ALPHABET_SIZE  
        shifted_character:str=chr(shifted_position+ord("a"))
    return shifted_character

def encrypt(message:str,key:int)->str:
    ciphertext:str =""
    
    for character in message:
          ciphertext += shift_char(character,key)
    return ciphertext

def decrypt(ciphertext:str,key:int)->str:
    plaintext: str = encrypt(ciphertext, -key) 
    return plaintext

message:str = input("Message: ")
key:int = int(input("Key:"))

ciphertext:str = encrypt(message ,key)
print("Ciphertext: ",ciphertext)

plaintext:str = decrypt(ciphertext,key)
print("Plaintext: ",plaintext)

assert message == plaintext

#tests cases
# print(shift_char("A", 3))
# print(shift_char("z", 1))
# print(shift_char("Y", 29))
# print(shift_char("c", -3))
# print(shift_char("7", 5))
# print(shift_char(" ", 3))
# print(encrypt("Meet at Contoso HQ!", 3))
# print(encrypt("Contoso HQ", -1))
# print(encrypt("Contoso HQ", 52))
# print(decrypt("Phhw dw Frqwrvr KT!", 3))
# print(decrypt("Cheud crqh 42, urrp 7.", 29))