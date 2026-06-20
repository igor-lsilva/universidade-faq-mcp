import os
import json
from groq import Groq
from faq_server import buscar_faq, consultar_calendario, verificar_documento

# Configure a sua API Key do Groq
os.environ["GROQ_API_KEY"] = ""
client = Groq()

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "buscar_faq",
            "description": "Busca informações sobre portal, senha, biblioteca e histórico.",
            "parameters": {
                "type": "object",
                "properties": {
                    "pergunta": {
                        "type": "string", 
                        "description": "Apenas uma palavra-chave simples do problema (exemplo: 'senha', 'portal', 'biblioteca')."
                    }
                },
                "required": ["pergunta"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_calendario",
            "description": "Busca datas e prazos de um curso.",
            "parameters": {
                "type": "object",
                "properties": {
                    "curso": {"type": "string", "description": "Nome do curso sem acento (ex: computacao, direito)"}
                },
                "required": ["curso"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "verificar_documento",
            "description": "Consulta o status de um documento.",
            "parameters": {
                "type": "object",
                "properties": {
                    "tipo": {"type": "string", "description": "Tipo do documento (ex: historico, certificado)"},
                    "ra": {"type": "string", "description": "Número do RA"}
                },
                "required": ["tipo", "ra"]
            }
        }
    }
]

DISPATCH = {
    "buscar_faq": buscar_faq,
    "consultar_calendario": consultar_calendario,
    "verificar_documento": verificar_documento
}

# Prompt limpo: sem regras agressivas, deixando o modelo agir naturalmente
SYSTEM = "Você é o assistente da secretaria da universidade. Responda às dúvidas dos alunos de forma amigável utilizando EXCLUSIVAMENTE as informações que você buscar no sistema."

def chat_secretaria():
    print("=== Secretaria Inteligente (FAQ) ===")
    print("Digite 'sair' para encerrar o atendimento\n")
    
    historico = [{"role": "system", "content": SYSTEM}]
    
    while True:
        user_msg = input("Aluno: ")
        if user_msg.lower() == 'sair':
            break
            
        historico.append({"role": "user", "content": user_msg})
        
        try:
            resp = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=historico,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.1,
                parallel_tool_calls=False
            )
            
            msg = resp.choices[0].message
            
            if msg.tool_calls:
                historico.append(msg.model_dump(exclude_unset=True))
                
                results = []
                for tc in msg.tool_calls:
                    fn = DISPATCH[tc.function.name]
                    args = json.loads(tc.function.arguments)
                    resultado_tool = fn(**args)
                    
                    # LOG DE DEBUG PARA VOCÊ VER A MÁGICA
                    print(f"\n[DEBUG DO SERVIDOR] Dado extraído do banco: {resultado_tool}\n")
                    
                    results.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "name": tc.function.name,
                        "content": str(resultado_tool)
                    })
                
                historico += results
                
                resp2 = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=historico,
                    temperature=0.1
                )
                resposta_final = resp2.choices[0].message.content
            else:
                resposta_final = msg.content
                
            print(f"Bot: {resposta_final}\n")
            historico.append({"role": "assistant", "content": resposta_final})
            
        except Exception as e:
            print(f"Erro: {str(e)}")

if __name__ == "__main__":
    chat_secretaria()
    

