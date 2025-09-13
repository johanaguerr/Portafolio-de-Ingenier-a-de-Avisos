# Este es un ejemplo ficticio, ya que Google Gemini puede variar según la librería usada
from google_generative_ai import GenerativeModel

model = GenerativeModel("gemini-pro")

prompt = "Resume en 2 frases qué es la inteligencia artificial."
response = model.generate_content(prompt)

print("Prompt:", prompt)
print("Respuesta:", response.text)
