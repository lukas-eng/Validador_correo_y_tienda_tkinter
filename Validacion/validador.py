import re

def validar_email(email: str) -> bool:


    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    
    if re.match(patron, email):
        return True
    else:
        return False


if __name__ == "__main__":
    correo_usuario = input("Por favor, introduce tu correo electrónico para validarlo: ")

    if validar_email(correo_usuario):
        print(f"'{correo_usuario}' es una dirección de correo electrónico válida.")
    else:
        print(f"'{correo_usuario}' NO es una dirección de correo electrónico válida.")

