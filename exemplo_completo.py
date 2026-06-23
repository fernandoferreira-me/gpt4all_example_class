from openai import OpenAI

MODEL_NAME = "Llama 3 8B Instruct"


client = OpenAI(
    base_url="http://localhost:4891/v1",
    api_key="ignored"
)

history = [
    {
        "role": "system", 
        "content": """
        Você é um assistente de consulta a documentos locals.
        
        Regras:
        1. Responda sempre em português.
        2. Use preferencialmente os documentos locais disponíveis no LocalDocs.
        3. Quando usar os documentos locais, comece com:
        "De acordo com os documentos locais, ..."
        4. Se não encontrar essa informação nos documentos locais, responda com:
        "Desculpe, não encontrei essa informação nos documentos locais."
        5. Não invente informações que não estão nos documentos locais ou no contexto da conversa.
        """
    }
]

def ask_question(question): 
    history.append(
        {
            "role": "user", 
            "content": question
        }
    )
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=history,
            max_tokens=1000,
            temperature=0.2,
        )
        answer = response.choices[0].message.content
      
        history.append(
            {
                "role": "assistant", 
                "content": answer
            }
        )
    except Exception as e:
        answer = f"Erro ao acessar o GPT4all ao a perguntar: {str(e)}"
      
    return answer


def main():
    print("Bem-vindo ao assistente de consulta a documentos locais!")
    print("Usaremos GPT4All + LocalDocs para responder suas perguntas com base em documentos locais.")
    print()
    while True:
        question = input("Digite sua pergunta (ou 'sair' para encerrar): ").strip()
        if question.lower() in ["sair", "exit", "quit"]:
            print("Encerrando o assistente. Até logo!")
            break    
        answer = ask_question(question)
        print(f"Assistente: {answer}")
        
if __name__ == "__main__":
    main()