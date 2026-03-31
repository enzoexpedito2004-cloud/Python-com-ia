#OBSERVAÇÃO:Esse codigo me inspirei no canal "dev aprender"
#Criando um chatbot simples sem blibliotecas de oppen ia ou hugging face
#A biblioteca os serve paraeditar texto no terminal
import os
def analizando_respostas(resposta,nome):
    if resposta==1:
        print("Sim! Todos os nossos produtos possuem garantia de 12 meses contra defeitos de fabricação.")
    elif resposta==2:
        print("Fazemos entrega para todo o Brasil. O prazo varia de acordo com o CEP.")
    elif resposta==3:
        print("Pode sim! Parcelamos em até 10x no cartão.")
    elif resposta==4:
        print("Sim. Você tem até 7 dias após o recebimento para solicitar troca ou devolução.")
    else:
        print("Aperte 1,2,3 ou 4 para selecionar pergunta ou ligue para telemarketing")

def bot_ativar():
    print("Oque eu posso ajudar?")
    nome=input("qual é o seu nome?")
    while True:
        resposta=int(input(f"Oque você gostaria de perguntar?{os.linesep}[1]Esse produto tem garantia?{os.
        linesep}[2]Vocês fazem entrega para minha cidade?{os.linesep}[3]Posso parcelar?{os.
        linesep}[4]Se eu não gostar do produto posso devolver?"))
        #Nessa função o bot vai ler as perguntas 
        #E processar as respostas 
        analizando_respostas(resposta,nome)
if __name__=='__main__':
    bot_ativar()