# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## Especialização: mentor de cibersegurança

Evolução educacional do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent), para o Bootcamp Santander Cibersegurança do Zero à Prática. A proposta é ensinar análise defensiva com uma melhoria: **formato padronizado de avaliação de risco**, incluindo contexto, evidência, impacto, probabilidade, severidade, correção e validação.

A especialização utiliza arquivos Markdown, não treinamento de modelos. Foi estruturada com apoio de IA. O roteiro, a revisão estática do exemplo e os testes Python foram desenvolvidos neste ambiente; não foram realizadas sessões no Hermes nem testes em servidores reais. Foi realizada uma validação complementar guiada no ChatGPT, com aplicação explícita da skill aos três cenários documentados. O carregamento automático e o comportamento no Hermes permanecem pendentes.

### Arquivos da especialização

| Arquivo | Papel |
| --- | --- |
| [SKILL.md](skills/vulnerability-analysis/SKILL.md) | Roteiro de análise |
| [README da skill](skills/vulnerability-analysis/README.md) | Explicação para estudantes |
| [Conhecimento](agent/knowledge/security-basics.md) | Conceitos, matriz e controles |
| [Persona](agent/persona.md) | Postura de mentor de segurança |
| [AGENTS.md](AGENTS.md) | Registro da skill e da base de conhecimento |
| [Exemplo inseguro](examples/app_vulneravel.py) | Construção de SQL para revisão estática, sem execução |
| [Exemplo corrigido](examples/app.py) | Consulta parametrizada e autenticação didática em SQLite |
| [Testes](tests/test_security_lab.py) | Regressão local com dados fictícios |
| [Relatório de revisão](evidencias/revisao.md) | Evidência de análise estática e cenários para o Hermes |
| [Saída dos testes](evidencias/testes.txt) | Resultados efetivamente executados |
| [Validação complementar no ChatGPT](evidencias/validacao-chatgpt.md) | Respostas geradas na aplicação guiada da skill e autoavaliação dos critérios |

### Validação complementar da skill

Os três cenários foram reproduzidos de forma guiada no ChatGPT: revisão de SQL e parametrização, análise de um servidor Ubuntu hipotético com contexto incompleto e classificação de severidade pela matriz de risco. A [evidência detalhada](evidencias/validacao-chatgpt.md) apresenta prompts, respostas, dados fictícios de continuação e limitações. Não se trata de uma execução independente do DIO Agent no Hermes, nem de prova de carregamento automático da skill.

### Como rodar no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs/getting-started/installation). No Windows, escolha a instalação nativa indicada na documentação ou WSL2, conforme preferência e requisitos. Configure um provedor de modelo de sua escolha; não compartilhe chaves de API.
2. Na página do seu fork, use **Code → Download ZIP** e extraia os arquivos (ou clone pela URL do seu repositório).
3. Abra o terminal do VS Code na pasta extraída, onde está este README e `AGENTS.md`. Inicie o harness com `hermes`.
4. Solicite a leitura de `AGENTS.md` e peça para usar a skill em um cenário autorizado. Veja os prompts no relatório de revisão. Se o agente não localizar a skill, confira o diretório atual.

### Testes locais sem Hermes

Com Python 3 instalado, na raiz do projeto:

```powershell
py examples/app.py
py -m unittest discover -s tests -v
```

No Linux ou macOS, use `python3` no lugar de `py`. Não há dependência externa para estes testes. O banco é criado em memória e descartado. O exemplo inseguro apenas constrói texto para análise estática; não executa uma consulta vulnerável nem simula um ataque a um serviço real.

Os testes verificam o login fictício, entradas inválidas e o tratamento de caracteres especiais. Não são uma certificação de segurança, nem validam o comportamento de um modelo no Hermes. O exemplo não é um sistema de autenticação pronto para produção (faltam, por exemplo, controles de abuso, sessões e configuração operacional).

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia contexto, riscos e medidas defensivas | "Quero revisar meu código de laboratório com você." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
