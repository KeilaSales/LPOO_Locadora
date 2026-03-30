import tkinter as tk
from tkinter import ttk, messagebox

class VeiculoListView:
    def __init__(self, root, lista_veiculos):
        self.root = root
        self.root.title("Locadora de Veículos")
        self.root.geometry("400x500")
        self.lista_veiculos = lista_veiculos

        tk.Label(root, text="Veículos Cadastrados", font=("Arial", 14, "bold"), pady=10).pack()

        
        self.lista_ui = tk.Listbox(root, width=50, height=15)
        self.lista_ui.pack(padx=20, pady=10)

        frame_botoes = tk.Frame(root)
        frame_botoes.pack(pady=10)

        tk.Button(frame_botoes, text="Novo", width=12, command=self.abrir_formulario).pack(side=tk.LEFT, padx=5)

        tk.Button(frame_botoes, text="Ver Info", width=12, command=self.exibir_detalhes).pack(side=tk.LEFT, padx=5)

        tk.Button(frame_botoes, text="Remover", width=12, command=self.remover_veiculo, fg="red").pack(side=tk.LEFT, padx=5)

        self.atualizar_tabela()

    def atualizar_tabela(self):
        self.lista_ui.delete(0, tk.END)
        for v in self.lista_veiculos:
            texto = f"{v.placa} - {v.__class__.__name__} ({v.categoria.name})"
            self.lista_ui.insert(tk.END, texto)

    def exibir_detalhes(self):
        selecao = self.lista_ui.curselection()
        if selecao:
            indice = selecao[0]
            veiculo = self.lista_veiculos[indice]
            messagebox.showinfo("Dados do Veículo", veiculo.exibir_dados())
        else:
            messagebox.showwarning("Atenção", "Selecione um veículo na lista!")

    def remover_veiculo(self):
        indice = self.lista_ui.curselection()
        if indice:
            if messagebox.askyesno("Confirmação", "Deseja remover este veículo?"):
                del self.lista_veiculos[indice[0]] # Remove da memória [cite: 19]
                self.atualizar_tabela() # Atualiza a interface [cite: 20]
        else:
            messagebox.showwarning("Atenção", "Selecione para remover!")

    def abrir_formulario(self):
        self.janela_cadastro = tk.Toplevel(self.root)
        self.janela_cadastro.title("Cadastro de Veículo")
        self.janela_cadastro.geometry("300x400")
        
        self.janela_cadastro.grab_set()

        tk.Label(self.janela_cadastro, text="Placa:", pady=5).pack()
        self.ent_placa = tk.Entry(self.janela_cadastro)
        self.ent_placa.pack()

        tk.Label(self.janela_cadastro, text="Tipo:", pady=5).pack()
        self.combo_tipo = ttk.Combobox(self.janela_cadastro, values=["Carro", "Motorhome"], state="readonly")
        self.combo_tipo.pack()

        tk.Label(self.janela_cadastro, text="Categoria:", pady=5).pack()
        self.combo_cat = ttk.Combobox(self.janela_cadastro, values=["ECONOMICO", "EXECUTIVO"], state="readonly")
        self.combo_cat.pack()

        tk.Label(self.janela_cadastro, text="Taxa Diária (R$):", pady=5).pack()
        self.ent_taxa = tk.Entry(self.janela_cadastro)
        self.ent_taxa.pack()

        tk.Button(self.janela_cadastro, text="Salvar", bg="green", fg="white", 
                  command=self.salvar_veiculo, pady=5).pack(pady=20)

    def salvar_veiculo(self):
        """Lógica para capturar, validar e instanciar (Passo 2.2 e 2.3)"""
        try:
            placa = self.ent_placa.get()
            tipo = self.combo_tipo.get()
            cat_str = self.combo_cat.get()
            taxa = float(self.ent_taxa.get()) # Valida se é numérico

            from model.veiculo import VeiculoFactory, Categoria
            nova_cat = Categoria.ECONOMICO if cat_str == "ECONOMICO" else Categoria.EXECUTIVO
            
            novo_veiculo = VeiculoFactory.criar_veiculo(tipo, placa, nova_cat, taxa)

            self.lista_veiculos.append(novo_veiculo)
            self.atualizar_tabela()
            
            self.janela_cadastro.destroy()
            messagebox.showinfo("Sucesso", "Veículo cadastrado com sucesso!")

        except ValueError:
            messagebox.showerror("Erro", "Taxa Diária deve ser um número válido! (Ex: 100.50)")
        except Exception as e:
            messagebox.showerror("Erro de Validação", str(e))


    