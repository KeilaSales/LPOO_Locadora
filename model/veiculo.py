from abc import ABC, abstractmethod
from enum import Enum
from model.EstadoVeiculo import Disponivel
from model.ExcecoesPersonalizadas import PlacaInvalidaError

class Categoria(Enum):
    ECONOMICO = "ECONOMICO"
    EXECUTIVO = "EXECUTIVO"

class Veiculo(ABC):
    def __init__(self, placa: str, taxa_diaria: float, categoria: Categoria = Categoria.ECONOMICO):
        self.placa = placa
        self.categoria = categoria
        self.taxa_diaria = taxa_diaria
        self.estado = Disponivel() # Atributo do Padrão State

    @property
    def placa(self):
        return self.__placa
    
    @placa.setter
    def placa(self, placa):
        if self.valida_placa(placa):
            self.__placa = placa
    
    @property
    def taxa_diaria(self):
        return self.__taxa_diaria
    
    @taxa_diaria.setter
    def taxa_diaria(self, taxa_diaria: float):
        if taxa_diaria < 0:
            raise ValueError("A taxa diária deve ser maior que zero.")
        self.__taxa_diaria = taxa_diaria

    def valida_placa(self, placa: str):
        placa = placa.strip().replace("-", "").upper()
        if len(placa) != 7:
            raise PlacaInvalidaError("Placa deve conter 7 caracteres")
        print(f"Placa {placa} válida!!")
        return True

    def alugar(self):
        self.estado.alugar(self)

    def devolver(self):
        self.estado.devolver(self)

    def realizar_manutencao(self):
        self.estado.realizar_manutencao(self)

    def exibir_dados(self):
        """Retorna os dados formatados para a interface [cite: 18]"""
        return (
            f"--- DETALHES DO VEÍCULO ---\n\n"
            f"Placa: {self.placa}\n"
            f"Tipo: {self.__class__.__name__}\n"
            f"Categoria: {self.categoria.name}\n"
            f"Taxa Diária: R$ {self.taxa_diaria:.2f}"
        )

class Carro(Veiculo):
    def __init__(self, placa: str, taxa_diaria: float, categoria: Categoria = Categoria.ECONOMICO):
        super().__init__(placa, taxa_diaria, categoria)
        self.valor_seguro = 50

class Motorhome(Veiculo):
    def __init__(self, placa: str, taxa_diaria: float = 0.0, categoria: Categoria = Categoria.ECONOMICO):
        super().__init__(placa, taxa_diaria, categoria)
        self.valor_seguro = 120

class VeiculoFactory:
    @staticmethod
    def criar_veiculo(tipo: str, placa: str, categoria: Categoria, taxa_diaria: float = 0.0):
        tipo_normalizado = tipo.strip().lower()
        if tipo_normalizado == "carro":
            return Carro(placa, taxa_diaria, categoria)
        elif tipo_normalizado == "motorhome":
            return Motorhome(placa, taxa_diaria, categoria)
        raise ValueError(f"Tipo inválido: {tipo}")