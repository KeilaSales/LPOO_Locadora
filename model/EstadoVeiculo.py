from abc import ABC, abstractmethod

class EstadoVeiculo(ABC):
    @abstractmethod
    def alugar(self, veiculo):
        pass

    @abstractmethod
    def devolver(self, veiculo):
        pass

    @abstractmethod
    def realizar_manutencao(self, veiculo):
        pass


class Disponivel(EstadoVeiculo):
    def alugar(self, veiculo):
        print(f"Veículo {veiculo.placa} alugado.")
        veiculo.estado = Alugado() 

    def devolver(self, veiculo):
        print("Veículo já está disponível.")

    def realizar_manutencao(self, veiculo):
        print(f"Veículo {veiculo.placa} enviado para manutenção.")
        veiculo.estado = EmManutencao()


class Alugado(EstadoVeiculo):
    def alugar(self, veiculo):
        print("Veículo já está alugado.")

    def devolver(self, veiculo):
        print(f"Veículo {veiculo.placa} devolvido.")
        veiculo.estado = Disponivel()

    def realizar_manutencao(self, veiculo):
        print("Não é possível enviar para manutenção, o veículo está alugado.")


class EmManutencao(EstadoVeiculo):
    def alugar(self, veiculo):
        print("Veículo em manutenção não pode ser alugado.")

    def devolver(self, veiculo):
        print(f"Veículo {veiculo.placa} saiu da manutenção e agora está disponível.")
        veiculo.estado = Disponivel()

    def realizar_manutencao(self, veiculo):
        print("Veículo já está em manutenção.")