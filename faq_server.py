from mcp.server.fastmcp import FastMCP

# Instância do servidor MCP
mcp = FastMCP("Universidade FAQ Server")

# === Base de Dados Mockada (Memória) ===
# === Base de Dados Mockada (Memória) ===
FAQS = {
    "portal": "Se você esqueceu a senha, saiba que o sistema não possui link de recuperação. O acesso ao portal do aluno é feito EXCLUSIVAMENTE utilizando seu RA e a senha padrão (sua data de nascimento com 8 dígitos).",
    "senha": "Se você esqueceu a senha, saiba que o sistema não possui link de recuperação. O acesso ao portal do aluno é feito EXCLUSIVAMENTE utilizando seu RA e a senha padrão (sua data de nascimento com 8 dígitos).",
    "biblioteca": "A biblioteca funciona de segunda a sexta, das 08h às 22h, e sábados das 08h às 12h.",
    "historico": "O histórico escolar pode ser solicitado pelo portal do aluno na aba 'Secretaria Virtual'."
}

CALENDARIOS = {
    "computacao": "Matrículas: 10/07 a 20/07 | Início das aulas: 05/08 | Provas P1: 25/09 a 30/09.",
    "direito": "Matrículas: 12/07 a 22/07 | Início das aulas: 05/08 | Provas P1: 01/10 a 06/10."
}

# Estrutura: RA -> Tipo de Documento -> Status
DOCUMENTOS = {
    "12345": {"historico": "Pendente de assinatura", "certificado": "Concluído"},
    "98765": {"historico": "Pronto para retirada", "certificado": "Em análise"}
}

# === Implementação das Tools ===
@mcp.tool()
def buscar_faq(pergunta: str) -> str:
    pergunta_lower = pergunta.lower()
    for chave, resposta in FAQS.items():
        # Busca simples por palavra-chave
        if chave in pergunta_lower:
            return resposta
    return "Não encontrei essa dúvida na base de FAQs. Por favor, reformule ou contate a secretaria."

@mcp.tool()
def consultar_calendario(curso: str) -> str:
    curso_lower = curso.lower()
    for chave, calendario in CALENDARIOS.items():
        if chave in curso_lower:
            return f"Calendário de {chave.capitalize()}: {calendario}"
    return f"Calendário do curso '{curso}' não encontrado no sistema."

@mcp.tool()
def verificar_documento(tipo: str, ra: str) -> str:
    if ra not in DOCUMENTOS:
        return f"Aluno com RA {ra} não encontrado na base de dados."
    
    tipo_lower = tipo.lower()
    for doc_chave, status in DOCUMENTOS[ra].items():
        if doc_chave in tipo_lower:
            return f"O status do seu {tipo} (RA: {ra}) é: {status}"
            
    return f"Nenhum pedido de '{tipo}' foi encontrado para o RA {ra}."

# === Implementação do Resource ===
@mcp.resource("faq://todas")
def listar_todas_faqs() -> str:
    linhas = ["=== BASE COMPLETA DE DÚVIDAS FREQUENTES ==="]
    for topico, resposta in FAQS.items():
        linhas.append(f"- Tópico ({topico}): {resposta}")
    return "\n".join(linhas)

if __name__ == "__main__":
    mcp.run(transport="stdio")