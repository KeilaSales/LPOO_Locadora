import tkinter as tk
from tkinter import ttk, messagebox
from views.veiculo_list_view import VeiculoListView
from model.veiculo import VeiculoFactory, Categoria

def iniciar_sistema():
    root = tk.Tk()

    veiculos_iniciais = [
        VeiculoFactory.criar_veiculo("carro", "ABC1D23", Categoria.ECONOMICO, 100.0),
        VeiculoFactory.criar_veiculo("motorhome", "XYZ9K88", Categoria.EXECUTIVO, 500.0),
        VeiculoFactory.criar_veiculo("carro", "LPO0202", Categoria.ECONOMICO, 120.0)
    ]
    
    app = VeiculoListView(root, veiculos_iniciais)
    
    root.mainloop()

if __name__ == "__main__":
    iniciar_sistema()