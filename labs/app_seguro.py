import sqlite3

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # MITIGADO: consulta parametrizada (prepared statement)
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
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
