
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

""""
comandos esenciales de Git 
git init
git clone
git status
git add
git add .
git commit
git commit -m
git push
git pull
git fetch
git branch
git checkout
git checkout -b
git merge
git rebase
git log
git log --oneline
git diff
git reset
git reset --hard
git stash
git stash pop
git remote -v
git remote add origin
git rm
git mv
git tag
git show
git config
git config --list
git restore
git cherry-pick
git blame
git reflog
git clean
git switch
git switch -c
git pull origin main
git push origin main
git --version
"""