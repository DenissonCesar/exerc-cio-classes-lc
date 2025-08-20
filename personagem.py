class personagem:

    def criar_personagem(n):
        personagens = []
        for i in range(n):
            nome = input("Nome do personagem: ")
            habilidade = input("Habilidade do personagem: ")
            origem = input("Origem do personagem: ")
            personagens.append(nome, habilidade, origem)

            