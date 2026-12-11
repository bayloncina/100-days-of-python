def format_name(f_name, l_name):
    formatted_name = f_name.title()
    formatted_last_name = l_name.title()
    return f" {formatted_name} : {formatted_last_name}"


name = input("Enter your name: ")
last_name = input("Enter your last name: ")
format_name(name, last_name)