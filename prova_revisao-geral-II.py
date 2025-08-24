import os

caminho = "/workspaces/codespaces-blank"
conteudo = os.listdir(caminho)
incremento = 0
for i in conteudo:
    incremento+=1 
    print(f"Este é o arquivo número {incremento}: {i}")