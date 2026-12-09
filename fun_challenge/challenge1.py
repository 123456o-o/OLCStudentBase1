#caesar encryption



alphabet = "abcdefghijklmnopqrstuvwxyz"
key = 1
# input_letter = input("What letter? ")
def encrypt_letter(alphabet, key, input_letter):
    #find pos of letter
    if input_letter in alphabet:
        pos_before = alphabet.index(input_letter)
        print(f"pos_before = {pos_before}")

    #add key to pos_before position

        pos_after = (pos_before + key) % 26


        print(f"pos_after = {pos_after}")

        encrypted_letter = alphabet[pos_after]

        return(encrypted_letter)
    else:
        return(input_letter)

# output = encrypt_letter(alphabet, key, input_letter)
# print(output)





def decrypt_letter(alphabet, key, input_letter):
    #find pos of letter
    if input_letter in alphabet:
        pos_before = alphabet.index(input_letter)
        print(f"pos_before = {pos_before}")

    #add key to pos_before position

        pos_after = (pos_before - key) % 26


        print(f"pos_after = {pos_after}")

        encrypted_letter = alphabet[pos_after]

        return(encrypted_letter)
    else:
        return(input_letter)

def encrypt_sentence(alphabets, key, sentence):
    out_encrypt = ""
    #loop through sentence
    for char in sentence:
        
        out_encrypt = out_encrypt + encrypt_letter(alphabet, key, char)
    return out_encrypt


# decout = decrypt_letter(alphabet, key, output)
# print(decout)

# s = input("Insert sentence: ")
# outword = encrypt_sentence(alphabet, key, s)
# print(outword)


def decrypt_sentence(alphabets, key, sentence):
    out_encrypt = ""
    #loop through sentence
    for char in sentence:
        
        out_encrypt = out_encrypt + decrypt_letter(alphabet, key, char)
    return out_encrypt

# f = input("Insert encrypted sentence: ")

# decrypted = decrypt_sentence(alphabet, key, f)
# print(decrypted)


def encryption_menu():
    # print("A : Set Key, B : Encrypt, C : Decrypt, D : Exit")
    print("    Encryption Programme    ")
    while True:
        print("A : Set Key, B : Encrypt, C : Decrypt, D : Exit")
        print("Default key is 1")
        choice = input("Choose option ")
        if not choice in "ABCD":
            print("Choice not available")
        if choice == "A":
            key = int(input("What key? "))
        if choice == "B":
            s = input("Insert sentence: ").lower()
            outword = encrypt_sentence(alphabet, key, s)
            print(outword)
        if choice == "C":
            f = input("Insert sentence: ").lower()
            deword = decrypt_sentence(alphabet, key, f)
            print(deword)
        if choice == "D":
            print("Noted. Exiting programme")
            break

encryption_menu()


    


     