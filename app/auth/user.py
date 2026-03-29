from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Usuário fake (simulação)
fake_user = {
    "username": "admin",
    "password": pwd_context.hash("123456")
}

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)


def authenticate_user(username: str, password: str):
    if username == fake_user["username"] and verify_password(password, fake_user["password"]):
        return {"username": username}
    return None