print("PROGRAM TO CHECK IF CHARACTER IS AN ALPHABET OR NOT")
char=input("Enter a single  character: ")
if char.isalpha() and len(char)==1:
    print("This letter is in the alphabet")
else:
    print("This character is not in alphabet")