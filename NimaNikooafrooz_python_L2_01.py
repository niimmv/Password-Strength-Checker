import getpass

###Receive input from the user###
user_name = input("Please enter your username: ")
user_password = getpass.getpass("Please enter your password: ")


###Checking if the input is empty###
if not user_name.strip():
    print("⚠️ Username cannot be empty. Please try again.") 

if not user_password.strip():
    print("⚠️ Password cannot be empty. Please try again.") 


###Start checking###
print("✅ Filter checks:")


score_counter = 0  #==>Security score counter


###1.The password must be longer than 8 characters.###
if len(user_password) > 8:
        print("✅ Password length is sufficient.")
        score_counter += 1
else:
    print("❌ Password is shorter than 8 characters.")
    
    
###2.The password must contain at least one letter (English).###    
has_letter = False
for char in user_password:
    if 'a' <= char.lower() <= 'z':
        has_letter = True
        break
if not has_letter:
    print("❌ Password does not contain any English letters")
else:
    print("✅ Contains at least one English letter.")
    score_counter += 1

    
###3.The password must contain at least one special character ($, @, !).###
special_char_status = False
special_char = ["!" , "@" , "$"]
for char in user_password :
    if char in special_char:
        special_char_status = True
        break
if not special_char_status:
    print("❌ Password does not contain any special characters.")
else:
    print("✅ Contains at least one special character.")
    score_counter += 1


###4.The password must contain at least one uppercase (English) letter.###
uppercase_char_status = False
for char in user_password:
    if 'A' <= char <= 'Z':
        uppercase_char_status = True
        break
if not uppercase_char_status:
    print("❌ Password does not contain any uppercase letters.")
else:
    print("✅ Contains at least one uppercase letter.")
    score_counter += 1

    
###5.The password should not be the same as the username.###
if user_name != user_password:
    print("✅ Password is not identical to the username.")
    score_counter += 1
else:
    print("❌ Password is identical to the username.")


###6.The password should not be the swapcase version of the username.###
if user_password == user_name.swapcase():
    print("❌ Password is the swapcase version of the username.")
else:
    print("✅ Password is not the swapcase version of the username.")
    score_counter += 1


###7.The password should not be the same as the username but with special replacement letters.###
similar_char = {
    "a" : ["a" , "@"],
    "i" : ["i" , "!"],
    "s" : ["s" , "$"],
    "o" : ["o" , "0"]
}

is_similar = True

if len(user_name) != len(user_password):
    is_similar = False
else:
    for i in range(len(user_name)):
        u_char = user_name[i].lower()
        p_char = user_password[i].lower()

        if u_char in similar_char:
            if p_char not in similar_char[u_char]:
                is_similar = False
                break
        else:
            if u_char != p_char:
                is_similar = False
                break
if is_similar and len(user_name) == len(user_password):
    print("❌ Password is a special-character version of the username (s → $, a → @).")
else:
    print("✅ Password is not a special-character version of the username.")
    score_counter += 1


###8.The password should not be one of the common passwords.###
common_pass = ("123456", "12345678", "12345", "111111", "123456789", "qwerty", "asdfgh", "zxcvbnm", "password", "admin", "P@s$w0rd")

if user_password in common_pass:
    print("❌ Password is one of the most common passwords.")
else:
    print("✅ Not a common password.")
    score_counter += 1



print(f"\n🔐 Final Score: {score_counter} out of 8")


###Scoring system###
if score_counter >= 7 :
    print("🔒 Security Level: Strong.")
elif  4 <= score_counter <= 6 :
    print ("🔒 Security Level: Medium")
else :
    print("🔒 Security Level: Very Weak")






    





