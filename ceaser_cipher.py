text=input("Enter the text to encrypt:")
position=int(input("Enter the position by which you want to shift:"))

alphabets=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q',
           'r','s','t','u','v','w','x','y','z']

def encrypt_text(original_text,shifting_position):
    encrypted_text=""
    for letter in text:
        shifted_pos=alphabets.index(letter) % 25 + shifting_position
        encrypted_text+=alphabets[shifted_pos]
    print(encrypted_text)
encrypt_text(text,position)
