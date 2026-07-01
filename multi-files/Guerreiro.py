from Player import Player;
class Guerreiro(Player):
    def __init__(self, nome: str, vidaMax: int, vida: float, forca: int):
        super().__init__(nome, vidaMax, vida);
        self.forca = forca;
    def atacar(self, alvo) -> None:
        print(f"{self.nome} acertou com a espada");
        alvo.receberDano(self.forca);