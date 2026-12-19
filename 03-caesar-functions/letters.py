def count_letters(message:str)->int:
    count = 0
    for character in message:
        if character.isalpha():
            count += 1
    return count

message:str = input("Message: ")
print("Letters: ",count_letters(message))

# test cases
# print(count_letters("Contoso HQ"))
# print(count_letters("TEA-250G"))
# print(count_letters("2026-11-01"))
# print(count_letters(""))