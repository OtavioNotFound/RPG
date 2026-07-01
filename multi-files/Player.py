from Personagem import Personagem;

class Player(Personagem):
    def __init__(self, nome: str, vidaMax: int, vida: float):
        super().__init__(nome, vidaMax, vida);
    
    def estaVivo(self) -> bool:
        return self._vida > 0;

    def curar(self, quantidade: int) -> None:
        self._vida += quantidade;
        if self._vida > self._vidaMax:
            self._vida = self._vidaMax;