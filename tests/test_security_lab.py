import unittest
from examples.app import autenticar, criar_banco, USUARIO_TESTE, SENHA_TESTE
from examples.app_vulneravel import montar_consulta_insegura


class TestSecurityLab(unittest.TestCase):
    def setUp(self):
        self.banco = criar_banco()
        self.addCleanup(self.banco.close)

    def test_conta_valida_com_apostrofo(self):
        self.assertTrue(autenticar(self.banco, USUARIO_TESTE, SENHA_TESTE))

    def test_senha_errada(self):
        self.assertFalse(autenticar(self.banco, USUARIO_TESTE, "errada"))

    def test_usuario_inexistente(self):
        self.assertFalse(autenticar(self.banco, "inexistente", SENHA_TESTE))

    def test_entrada_vazia(self):
        self.assertFalse(autenticar(self.banco, "", ""))

    def test_caracteres_especiais_sao_dados(self):
        self.assertFalse(autenticar(self.banco, "nome'com; sinal", SENHA_TESTE))
        self.assertEqual(self.banco.execute("SELECT COUNT(*) FROM contas").fetchone()[0], 1)

    def test_exemplo_inseguro_apenas_constroi_texto(self):
        sql = montar_consulta_insegura(USUARIO_TESTE)
        self.assertIn(USUARIO_TESTE, sql)
        # Não executar o SQL inseguro: a revisão é apenas estática.
        self.assertIsInstance(sql, str)


if __name__ == "__main__":
    unittest.main()
