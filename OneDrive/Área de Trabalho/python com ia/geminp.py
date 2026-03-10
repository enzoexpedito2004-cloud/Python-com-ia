#Nesse codigo vamos criar um gemini
#Vamos usar o Streamlit por rodar o codigo por cada atualização
#E roda o python no back end e no front end criando aplicações
#instalar a ia :pip install -U google-generativeai streamlit
#instalar o sistema do streamlit :pip install streamlit
#Para rodar o arquivo no sistema :streamlit run nome_do_arquivo.py
import streamlit as s
import google.generativeai as genai
#chave que eu peguei da google ai studio
genai.configure(api_key="AIzaSyAPTcLRyq9DGnuHs35GaCQjq_PkusJuMGU")
if "model_name" not in s.session_state:
    try:
        #Busca os modelos que minha chave pode usar
        modelos_possiveis = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        #Tenta priorizar o flash 1.5, se não existir, pega o primeiro da lista
        if "models/gemini-1.5-flash" in modelos_possiveis:
            s.session_state["model_name"] = "models/gemini-1.5-flash"
        else:
            s.session_state["model_name"] = modelos_possiveis[0]
    except Exception as e:
        s.error(f"Erro ao listar modelos: {e}")
        s.session_state["model_name"] = "models/gemini-1.5-flash" #Fallback
#Pegando o modelo encontrado
model = genai.GenerativeModel(s.session_state["model_name"])
#Titulo da IA
s.title("Project W")
s.caption(f"Modelo ativo: {s.session_state['model_name']}") #Para ver o modelo de ia que ele escolheu
#inicializando a lista de mensagens
#limpando a lista para novas mensagens
if "mensagem_list" not in s.session_state:
    s.session_state["mensagem_list"] = []
#fazendo loop para o programa rodar em quanto o usuario tiver mandando mensagem
#O role é o nome dele e content é sua mensagem
for msg in s.session_state["mensagem_list"]:
    with s.chat_message(msg["role"]):
        s.write(msg["content"])
#Colocando o chat para o usuario digitar
prompt=s.chat_input("Digite algo...")
#as mensagem são feitas em dicionario cada um
if prompt:
    with s.chat_message("user"):
        s.write(prompt)
    #user é o nome e prompt é a variavel com a mensagem dele
    s.session_state["mensagem_list"].append({"role": "user", "content": prompt})
    try:
        #Aqui vamos ver a resposta da IA
        response = model.generate_content(prompt)
        if response.text:
            with s.chat_message("assistant"):
                s.write(response.text)
            s.session_state["mensagem_list"].append({"role": "assistant", "content": response.text})   
    except Exception as e:
        s.error(f"Problemas tecnicos:{e}")