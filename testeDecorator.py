from model.veiculo import VeiculoFactory, Categoria
from model.ServicoAdicional import ComGPS, ComCadeirinha

carro = VeiculoFactory.criar_veiculo("carro", "ABC1D23", Categoria.ECONOMICO, 100.0)
print(f"Diária base: R$ {carro.taxa_diaria}")

carro_com_gps = ComGPS(carro)
print(f"Diária com GPS: R$ {carro_com_gps.taxa_diaria}")

carro_combo = ComCadeirinha(carro_com_gps)
print(f"Diária com GPS e Cadeirinha: R$ {carro_combo.taxa_diaria}")