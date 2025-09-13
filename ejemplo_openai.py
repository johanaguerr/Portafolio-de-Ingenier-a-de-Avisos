import openai

# Ejemplo básico de prueba con OpenAI
openai.api_key = "TU_API_KEY"

prompt = "Explica en 3 frases qué es procesamiento de lenguaje natural."
response = openai.Completion.create(
    engine="text-davinci-003",
    prompt=prompt,
    max_tokens=100
)

print("Prompt:", prompt)
print("Respuesta:", response.choices[0].text.strip())
