from caesar import decrypt , encrypt

if __name__== "__main__":
    while True: #infinite loop
        print("1.Encrypt")
        print("2.Decrypt")
        print("3.quit")
        choice:str= input("Choice: ")

        if choice == "1":
            message:str = input("Message: ")
            key:int = int(input("Key: "))
            ciphertext:str= encrypt(message,key)
            print("Ciphertext: ",ciphertext)

        elif choice == "2":
            message:str = input("Message: ")
            key:int = int(input("Key: "))
            plaintext:str = decrypt(ciphertext,key)
            print("Plaintext:", plaintext)

        elif choice == "3":
            print("Goodbye.")
            break
            
        else:
            print("Invalid choice.")



