#Aqui vamos falar sobre hugging face!Vamos usar a verção distilbart-cnn-12-6
#Essa verção ela é um interpretador de texto 
#Ou seja eu coloco o texto em uma var
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
leve="sshleifer/distilbart-cnn-12-6"
tradutor= AutoTokenizer.from_pretrained(leve)
model = AutoModelForSeq2SeqLM.from_pretrained(leve)
#Texto para a ia resumir
prompt="""Alphabet Inc. is an American multinational technology conglomerate holding company headquartered in Mountain View, California. It was created through a restructuring of Google on October 2, 2015,[2] and became the parent holding company of Google and several former Google subsidiaries.[3][4][5] Alphabet is listed on the large-cap section of the Nasdaq under the ticker symbols GOOGL and GOOG; both classes of stock are components of major stock market indices such as the S&P 500 and Nasdaq-100. Alphabet has been described as a Big Tech company.
The establishment of Alphabet Inc. was prompted by a desire to make the core Google business "cleaner and more accountable" while allowing greater autonomy to group companies that operate in businesses other than Internet services.[4][6] Founders Larry Page and Sergey Brin announced their resignation from their executive posts in December 2019, with the CEO role to be filled by Sundar Pichai, who is also the CEO of Google. Page and Brin remain employees, board members, and controlling shareholders of Alphabet Inc"""
#Transformando o texto em numero
numero_ia=tradutor(prompt,return_tensors="pt")
#Agora vou fazer ela ler o texto escrito em numero
ia_leia_numero=model.generate(numero_ia["input_ids"])
#E agora a ia vai formar a resposta em lingua humana em ingles
resumo=tradutor.batch_decode(ia_leia_numero,skip_special_tokens=True)
#Printar a resposta na tela
print(resumo[0])
