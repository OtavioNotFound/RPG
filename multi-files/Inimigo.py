from Personagem import Personagem;

class Inimigo(Personagem):
    def __init__(self, nome: str, vidaMax: int, vida: float, forca: int):
        super().__init__(nome, vidaMax, vida);
        self.forca = forca;
        
    def atacar(self, alvo) -> None:
        print(f"{self.nome} atacou");
        alvo.receberDano(self.forca);

    def estaVivo(self) -> bool:
        return self._vida > 0;