# Fundamentos de segurança da informação

## Conceitos

- **Ativo:** informação, sistema, serviço ou recurso com valor para uma organização.
- **Vulnerabilidade:** fraqueza que pode comprometer um ativo.
- **Ameaça:** circunstância ou agente capaz de causar dano explorando uma fraqueza.
- **Risco:** possibilidade de uma ameaça produzir impacto sobre um ativo, considerando exposição e controles existentes.
- **Controle:** medida que reduz a probabilidade ou o impacto.
- **Risco residual:** o risco que permanece após a aplicação dos controles.

## Tríade CIA / CID

| Princípio | Objetivo | Exemplo de controle |
| --- | --- | --- |
| Confidencialidade | Impedir divulgação não autorizada | Controle de acesso e criptografia |
| Integridade | Evitar alterações indevidas | Permissões e verificação de dados |
| Disponibilidade | Preservar acesso legítimo a serviços e dados | Redundância e backups testados |

## Matriz educacional de risco

Impacto: 1 = efeito limitado; 2 = prejuízo relevante e recuperável; 3 = dano grave ou interrupção crítica. Probabilidade: 1 = remota com controles fortes; 2 = plausível; 3 = provável mediante exposição e condições favoráveis. Use evidências; não atribua números arbitrários.

| Impacto / probabilidade | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 1 baixa | 2 baixa | 3 média |
| 2 | 2 baixa | 4 média | 6 alta |
| 3 | 3 média | 6 alta | 9 crítica |

A matriz é uma ferramenta de priorização didática; não representa CVSS. Quando o contexto mudar, revise a classificação.

## Segurança de aplicações

SQL Injection (CWE-89) pode ocorrer quando dado externo é incorporado à sintaxe SQL. Consultas parametrizadas separam a instrução dos valores. Identificadores dinâmicos, como nomes de colunas, exigem outra estratégia, como mapeamento fixo de opções permitidas. Limite as permissões do usuário de banco, evite expor mensagens de erro e proteja senhas com algoritmos apropriados de derivação de chave.

OWASP descreve classes de riscos e práticas de prevenção; CWE identifica tipos de fraquezas; CVE identifica vulnerabilidades divulgadas; ATT&CK descreve comportamentos adversários. T1190 (Exploit Public-Facing Application) pode ser relevante quando uma falha em aplicativo acessível externamente é explorada para acesso inicial. Não é sinônimo de SQL Injection.

## Defesa em profundidade

- Atualize sistemas e dependências, valide procedência e acompanhe avisos oficiais.
- Controle acesso e privilégios; MFA quando aplicável; proteja segredos fora do código.
- Restrinja exposição, segmente redes, revise regras de firewall e monitore logs sem registrar senhas.
- Faça backups e teste recuperação; defina um plano de resposta.
- Revise mudanças e execute testes automatizados antes da produção.
- Trabalhe apenas em ativos próprios ou explicitamente autorizados.

## Referências

- [OWASP — SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK — T1190](https://attack.mitre.org/techniques/T1190/)
- [Python — sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [FIRST — CVSS](https://www.first.org/cvss/)
