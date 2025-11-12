#iniciando um jogo de perguntas
print("JOGO DE PERGUNTAS")

print("O jogo será trabalhado na forma de utilizar dados externos, para desenvolver respostas")
#Pensar em um tema...

nome = input("Qual é seu nome?")
print("oi",nome)

pontos = 0;

matemático = input("Qual foi o matemático que desenvolveu a seguinte fórmula, a2= b2 + c2")
if matemático == "Pitágoras" or matemático == "pitagoras":
    print("Parabéns", nome, "você acertou")
    pontos += 1
else:
    print("Que pena", nome, "você errou")

futebol = input("Quem foi o rei do futzin dos cria")
if futebol == "Pelé" or futebol == "pelé" or futebol == "Pele":
    print("Parabéns", nome, ", você acertou.")
else:
    print("Que pena", nome, "você errou")
   
perguntas_top = input(" Em que ano o Brasil declarou sua independência de Portugal? ")
if perguntas_top == "1822":
    print("Correto!")
    pontuacao += 1
else:
    print("Errado! Resposta certa: 1822")

perguntas_top = input(" Quem foi o primeiro imperador do Brasil? ")
if perguntas_top in ["dom pedro i", "d. pedro i"]:
    print("Correto!")
    pontuacao += 1
else:
    print("Errado! Resposta certa: Dom Pedro I")

perguntas_top = input(" Qual lei libertou os filhos de mulheres escravizadas nascidos a partir de 1871? ")
if perguntas_top == "lei do ventre livre":
    print("Correto!")
    pontuacao += 1
else:
    print("Errado! Resposta certa: Lei do Ventre Livre")

perguntas_top = input(" Qual rainha da França foi executada durante a Revolução Francesa? ")
if resposta == "maria antonieta":
    print("Correto!")
    pontuacao += 1
else:
    print("Errado! Resposta certa: Maria Antonieta")

perguntas_top = input(" Quem foi o líder militar francês que se tornou imperador após a Revolução Francesa? ")
if resposta == "napoleão bonaparte" or resposta == "napoleao bonaparte":
    print("Correto!")
    pontuacao += 1
else:
    print("Errado! Resposta certa: Napoleão Bonaparte")

perguntas_top = input(" Em que ano terminou a Segunda Guerra Mundial? ")
if resposta == "1945":
    print("Correto!")
    pontuacao += 1
else:
    print(" Errado! Resposta certa: 1945")

perguntas_top = input(" Como se chamava o sistema de trabalho forçado imposto aos indígenas pelos colonizadores portugueses? ")
if resposta in ["trabalho compulsório", "mão de obra indígena", "mao de obra indigena", "escambo"]:
    print(" Correto!")
    pontuacao += 1
else:
    print(" Errado! Resposta certa: Trabalho compulsório / Escambo")

perguntas_top = input(" Qual foi o nome da lei que pôs fim definitivo à escravidão no Brasil em 1888? ")
if resposta == "lei áurea" or resposta == "lei aurea":
    print("Correto!")
    pontuacao += 1
else:
    print(" Errado! Resposta certa: Lei Áurea")

# Resultado final
print(f"🏁 Fim do quiz! Você acertou {pontuacao} de 8 perguntas.")
if pontuacao == 8:
    print("🎉 Parabéns! Você é um mestre em História!")
elif pontuacao >= 5:
    print("👏 Muito bom! Você foi bem!")
else:
    print("📖 Continue estudando, você vai melhorar!")
