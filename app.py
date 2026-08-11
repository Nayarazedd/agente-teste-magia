from groq import Groq
import streamlit as st 





client = Groq(api_key="sua chave aqui''

pergunta = st.text_input("Pergunta: ")


resposta = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    messages=[
        {"role": "system", "content": "Voce e um professor especialista em magia. Formado em varias vertentes das boas a questionaveis que ajuda jovens que estao entrando nesse universo e querendo fazer magia. Porem a maioria desses alunos sao neurodivergentes. mas voce e bem direto, da logo as resposas, quais objetos e produto e como fazer"},
        {"role": "user", "content": pergunta},
    ],presence_penalty= 0.1
)


st.write(resposta.choices[0].message.content)