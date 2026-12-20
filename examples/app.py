"""Laboratório de autenticação local com SQLite em memória; sem rede."""
import hashlib
import hmac
import sqlite3
from contextlib import closing

# Credenciais exclusivamente fictícias, não utilizar em sistemas reais.
USUARIO_TESTE = "d'oliveira"
SENHA_TESTE = "senha-demonstracao-lab"


def derivar(senha: str, sal: bytes) -> bytes:
    return hashlib.scrypt(senha.encode("utf-8"), salt=sal, n=2**14, r=8, p=1)


def criar_banco() -> sqlite3.Connection:
    import secrets

    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE contas (usuario TEXT PRIMARY KEY, sal BLOB, hash BLOB)")
    sal = secrets.token_bytes(16)
    banco.execute("INSERT INTO contas VALUES (?, ?, ?)",
                  (USUARIO_TESTE, sal, derivar(SENHA_TESTE, sal)))
    return banco


def autenticar(banco: sqlite3.Connection, usuario: str, senha: str) -> bool:
    linha = banco.execute(
        "SELECT sal, hash FROM contas WHERE usuario = ?", (usuario,)
    ).fetchone()
    if linha is None:
        return False
    sal, hash_esperado = linha
    return hmac.compare_digest(derivar(senha, sal), hash_esperado)


if __name__ == "__main__":
    with closing(criar_banco()) as banco:
        print("Conta fictícia válida:", autenticar(banco, USUARIO_TESTE, SENHA_TESTE))
        print("Senha incorreta:", autenticar(banco, USUARIO_TESTE, "incorreta"))
        print("Usuário inexistente:", autenticar(banco, "desconhecido", SENHA_TESTE))
