#OBSERVAÇÃO:Esse codigo eu me Inspirei no Lira da hashtag
#Aqui vamos falar sobre hugging face!Vamos usar a verção distilbart-cnn-12-6
#Essa verção ela é um interpretador de texto 
#Ou seja eu coloco o texto em uma var
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
leve="sshleifer/distilbart-cnn-12-6"
tradutor= AutoTokenizer.from_pretrained(leve)
model = AutoModelForSeq2SeqLM.from_pretrained(leve)
#Texto para a ia resumir
prompt="""Hello there! This is a demonstration of advanced neural speech synthesis. We are currently testing the model's ability to navigate complex sentence structures, maintain consistent prosody, and deliver a natural-sounding performance.
From the subtle nuances of a calm conversation to the crisp clarity required for professional narration, every phoneme matters. It’s fascinating to see how far we’ve come—moving past the robotic tones of the past into a future where AI can communicate with genuine warmth and precision. I wonder, how does this voice sound to you today?"""
#Transformando o texto em numero
numero_ia=tradutor(prompt,return_tensors="pt")
#Agora vou fazer ela ler o texto escrito em numero
ia_leia_numero=model.generate(numero_ia["input_ids"])
#E agora a ia vai formar a resposta em lingua humana em ingles
resumo=tradutor.batch_decode(ia_leia_numero,skip_special_tokens=True)
#Printar a resposta na tela
print(resumo[0])
