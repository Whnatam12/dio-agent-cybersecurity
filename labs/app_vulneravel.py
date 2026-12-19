import sqlite3

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # VULNERÁVEL: concatenação direta de entrada do usuário na query SQL
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user is not None

if __name__ == "__main__":
    u = input("Usuário: ")
    p = input("Senha: ")
    if login(u, p):
        print("Acesso permitido")
    else:
        print("Acesso negado")
