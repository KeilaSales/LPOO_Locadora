from model.veiculo import VeiculoFactory, Categoria

##carro = VeiculoFactory.criar_veiculo("carro", "ABC1D23", Categoria.ECONOMICO, 100)

##print(f"Estado inicial: {type(carro.estado).__name__}")

##carro.alugar() 
##carro.alugar()
##carro.devolver() 
##carro.realizar_manutencao()
##carro.alugar() 

try:
    carro = VeiculoFactory.criar_veiculo("carro", "ABC1D23", Categoria.ECONOMICO, 100.0)
    print(f"Estado Inicial: {type(carro.estado).__name__}")
    
    carro.alugar()
    print(f"Estado após alugar: {type(carro.estado).__name__}")
    
    carro.devolver()
    print(f"Estado após devolver: {type(carro.estado).__name__}")
except Exception as e:
    print(f"Erro ao testar: {e}")