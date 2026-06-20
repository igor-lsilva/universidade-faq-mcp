# 🎓 Universidade FAQ - Agente Inteligente com MCP

Este repositório contém a resolução da Atividade Extra-Classe para a criação de um Assistente Virtual para a secretaria de uma universidade. O objetivo do sistema é automatizar e reduzir a carga de e-mails diários (200+ mensagens repetitivas) resolvendo dúvidas frequentes dos alunos de forma autônoma.

A arquitetura foi desenvolvida utilizando o padrão **Model Context Protocol (MCP)**, que separa a base de dados (Servidor local) do motor de raciocínio lógico (Agente IA via Groq e Llama 3.3).

## 🗂️ Estrutura do Projeto

* `faq_server.py`: O Servidor MCP. Ele atua como o banco de dados simulado da universidade, expondo as ferramentas (`buscar_faq`, `consultar_calendario`, `verificar_documento`) de forma isolada.
* `agent_faq.py`: O Agente Autônomo. Roda um loop de conversação em linguagem natural, acionando as ferramentas (Tool Calling) do servidor para buscar dados antes de responder ao aluno.

## ⚙️ Instalação e Configuração

1. Instale as dependências necessárias:
   ```bash
   pip install mcp groq