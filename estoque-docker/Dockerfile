FROM python:3.12-slim
#Essa linha define a imagem base.
#Ou seja, o Docker vai começar usando uma imagem oficial do Python 3.12, na versão slim, que é mais leve e enxuta.

#O que isso significa na prática?
#já vem com Python instalado
#já tem o ambiente básico pronto
#evita que você precise instalar Python manualmente no container
#------------------------------------------------------------------

WORKDIR /app

#Quando o container estiver rodando, o Docker vai considerar /app como a pasta principal do projeto.
#Isso ajuda porque os comandos seguintes vão ser executados dentro dessa pasta.

#------------------------------------------------------------------

COPY . .

#o primeiro . significa: “da pasta atual do seu computador”
#o segundo . significa: “para a pasta atual do container”, que nesse caso é /app

#------------------------------------------------------------------

CMD ["python", "main.py"]

# Essa linha define o comando que será executado quando o container iniciar.