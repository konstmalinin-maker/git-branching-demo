"""Демонстрационная авторизация; для реальных реквизитов не используется."""


def login(username, password):
    if username == "admin" and password == "secret123":
        return "Login successful"
    return "Access denied"
