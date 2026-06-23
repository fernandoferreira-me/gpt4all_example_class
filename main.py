from openai import OpenAI


def main():
    client = OpenAI(
        base_url="http://localhost:4891/v1",
        api_key="ignored"
    )
    
    response = client.chat.completions.create(
        model="Llama 3 8B Instruct",
        messages=[
            {"role": "user", "content": "Quem é o Lionel Messi?"}
        ],
        max_tokens=1000,
        temperature=0.3,
    )
    
    text = response.choices[0].message.content
    return text

if __name__ == "__main__":
    result = main()
    print(result)