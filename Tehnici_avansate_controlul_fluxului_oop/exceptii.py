

# try:
#     str1 = input("Enter the first string: ")
#     str2 = input("Enter the second string: ")
#     result = str1 / str2


# except TypeError: 
#     print('String cant be devided')
# except :
#     print('Mariana nu e acasa')
# finally:
#     print("Goodbye")

def customer_email_verification(our_list):
    if not '@' in our_list:
        raise ValueError('Invalid email adress')



customers = [
    'floricamiguel','mananc@supacupaiu','dragonusaul@salbatic' ,\
    'cerasela@ta','pedofiluldel@buftea','iepurasulfrumos',
    'cosolul@andrei','mercenaruldinvi@tata','andrialuptacusabia'
]

for customer in customers:
    try:
        customer_email_verification(customer)
        print(f'Email validat {customer}')
    except ValueError as e:
        print(f"Error: {e} ({customer})")