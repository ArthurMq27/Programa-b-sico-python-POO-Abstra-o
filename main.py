class Ps5():
    def __init__(self, cor:str, tamanho:float, qtd_controles: int, modelo: str):
        self.cor = cor
        self.tamanho = tamanho
        self.qtd_controles = qtd_controles
        self.modelo = modelo
        self.ligado = False
        self.jogando = False

    def  ligar(self):
        if self.ligado:
            return "Seu Ps5 já está Ligado!"
        else:
            self.ligado = True
            return "Pronto, Seu Ps5 está Ligado!"
        
    def desligar(self):
        if self.ligado:
            return "Desligando..."
            self.ligado = False
        else:
            return "Seu Ps5 já está Desligado!"
        
    def jogar_rocketLeague(self):
        if self.ligado:
            if self.jogando:
                return "Você já está jogando, feche o jogoa aberto primeiro."
            else:
                self.jogando = True
                return "Entrando em Rocket League..."
        else:
            return "Ligue o Console Primeiro."
    def jogar_mk11(self):
        if self.ligado:
            if self.jogando:
                return "Você já está jogando, feche o jogo aberto primeiro."
            else:
                self.jogando = True
                return "Entrando em Mortal Kombat 11..."
        else:
            return "Ligue o Console Primeiro."
    def fechar_jogo(self):
        if self.ligado:
            if self.jogando:
                self.jogando = False
                return "Fechando Jogo..."
            else:
                return "Sem jogo disponivel para fechar."
        else:
            return "Ligue o Console Primeiro."  

playstation5 = Ps5(modelo="Slim", cor="Branco", tamanho=27.50, qtd_controles=2)

print("--------------- MENU PLAYSTATION 5 ---------------\n")
print(f"Seu Ps5 é do Modelo: {playstation5.modelo}")
print(f"Seu Ps5 é da Cor: {playstation5.cor}")
print(f"Seu Ps5 tem {playstation5.qtd_controles} Controles \n")
print(playstation5.ligar())
print(playstation5.jogar_rocketLeague())
print(playstation5.jogar_mk11())
print(playstation5.fechar_jogo())
print(playstation5.jogar_mk11())
print(playstation5.fechar_jogo())
print(playstation5.desligar())