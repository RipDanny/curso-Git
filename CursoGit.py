
import getpass
import hashlib

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

users_db = {
    "danny": hash_password("contraseña"),
    "maria": hash_password("otraClave123")
}

def autenticar(usuario: str, password: str) -> bool:
    hashed = hash_password(password)
    return users_db.get(usuario) == hashed

def main():
    usuario = input("Usuario: ")
    # getpass oculta la contraseña mientras la escribes
    contrasena = getpass.getpass("Contraseña: ")

    if autenticar(usuario, contrasena):
        print("Autenticación exitosa. Bienvenido/a")
    else:
        print("Usuario o contraseña incorrectos.")

if __name__ == "__main__":
    main()
