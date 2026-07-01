from Player import Player;
class Arqueiro(Player):
    def __init__(self, nome: str, vidaMax: int, vida: float, flechas: int):
        super().__init__(nome, vidaMax, vida);
        self.flechas = flechas;
    def atacar(self, alvo) -> None:
        if self.flechas > 0:
            print(f"{self.nome} atirou no inimigo");
            self.flechas -= 1;
            alvo.receberDano(20);
        else:
            print(f"{self.nome} tá sem flecha");