from Habilidade import Habilidade;

class Cura(Habilidade):
    def usar(self, usuario, alvo) -> None:
        print(f"{usuario.nome} usa Cura Divina!");
        usuario.curar(30);

class AtaqueVenenoso(Habilidade):
    def usar(self, usuario, alvo) -> None:
        print(f"{usuario.nome} usa um Golpe Venenoso em {alvo.nome}!");
        alvo.receberDano(15);
