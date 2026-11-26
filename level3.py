#cybersecurity analyst program
#step1: create variable
"""
username = "admin_user"
password = "Secure@1234"
ip_address = "10.10.10.10"

failed_attempts = 3
account_active = True
"""
username = input("Enter your name: ")
password = input("Enter your Password: ")
account_active = input("Enter your account status: ")
failed_attempts = input("Enter Your Attempts: Jess")
ip_address = input("Enter your IP address: ")
#step 2 : print all the variables

print("=============USER SECURITY INFO==============")

print("username:", username)
print("password:",password)
print("failed login attemps:",failed_attempts)
print("account status:", account_active)
print("IP address",ip_address)

#step 3

print("==========Data types=========")

print ("datatype of the username:", type(username))
print ("datatype of the password:", type(password))
print ("datatype of the attempts:", type(failed_attempts))
print ("datatype of account status:", type(account_active))
print ("datatype of the IP Address:", type(ip_address))


sentence = f"My Name is {username} and IP address is {ip_address}"

print(sentence)