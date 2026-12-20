"""Exemplo de construção insegura de SQL para revisão estática.

Esta função somente devolve texto. Não executa SQL, não abre banco e não
oferece servidor ou autenticação. Não reutilize em aplicações reais.
"""


def montar_consulta_insegura(usuario: str) -> str:
    return "SELECT usuario FROM contas WHERE usuario = '" + usuario + "'"
