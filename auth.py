"""Учебный модуль авторизации."""


def login(username, password):
    if username == "admin" and password == "secret":
        return "Login successful"
    return "Access denied"
