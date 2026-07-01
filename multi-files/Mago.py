from Player import Player;
class Mago(Player):
    def __init__(self, nome: str, vidaMax: int, vida: float, mana: int):
        super().__init__(nome, vidaMax, vida);
        self.mana = mana;
    def atacar(self, alvo) -> None:
        print(f"{self.nome} lançou uma bola de fogo");
        alvo.receberDano(30);