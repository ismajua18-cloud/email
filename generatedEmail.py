def generate_email(last_name, first_name):
    last_name_part = last_name[:5]
    first_initial = first_name[0]
    email = f"{last_name_part}{first_initial}@ewu.edu"
    return email
first_name = input("Please enter your first name: ")
last_name = input("Please enter your last name: ")
email_adress = generate_email(last_name, first_name)
print("your email adress is:", email_adress)
