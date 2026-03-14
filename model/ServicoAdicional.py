from model.veiculo import Veiculo

class ServicoAdicionalDecorator(Veiculo):
    def __init__(self, veiculo_decorado: Veiculo):
        self.veiculo_decorado = veiculo_decorado

    @property
    def placa(self):
        return self.veiculo_decorado.placa

    @property
    def categoria(self):
        return self.veiculo_decorado.categoria

    @property
    def taxa_diaria(self):
        return self.veiculo_decorado.taxa_diaria

    @property
    def valor_seguro(self):
        return self.veiculo_decorado.valor_seguro

class ComGPS(ServicoAdicionalDecorator):
    @property
    def taxa_diaria(self):
        # Soma 20 ao valor que vem do veículo decorado
        return self.veiculo_decorado.taxa_diaria + 20.0

class ComCadeirinha(ServicoAdicionalDecorator):
    @property
    def taxa_diaria(self):
        # Soma 15 ao valor que vem do veículo decorado
        return self.veiculo_decorado.taxa_diaria + 15.0