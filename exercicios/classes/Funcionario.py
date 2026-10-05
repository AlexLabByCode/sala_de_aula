class Funcionario:
    
    nome = ""
    cargo = ""
    salario = 0.0
    
    def __init__(self, nome:str, cargo:str, salario:float):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario
        
    def aumentar_salario(self):
        if self.cargo == "Estagiário":
            self.salario += self.salario * 0.05            
        else:
            self.salario += self.salario *  0.10
            
funcionario = Funcionario("Alexandre", "Estagiário", 1500.00)
funcionario.aumentar_salario()
print(f"Nome: {funcionario.nome} | Cargo: {funcionario.cargo}")
print(f"Salário: R$ {funcionario.salario:.2f}")