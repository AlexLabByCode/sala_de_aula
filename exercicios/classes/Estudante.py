class Estudante:
    
    nome = ""
    notas = []
    
    def __init__(self, nome:str):
        self.nome = nome
        self.notas = []
        
    def adicionar_nota(self, nota:float):
        self.notas.append(nota)
        
    def calcular_media(self):
        return sum(self.notas) / len(self.notas)
        
    def verificar_aprovacao(self):
        if self.calcular_media() >= 7:
            return "Aprovado"
        else:
            return "Reprovado"
            
estudante = Estudante("Alexandre")
estudante.adicionar_nota(8.0)
estudante.adicionar_nota(7.0)
estudante.adicionar_nota(9.0)
#estudante.adicionar_nota(7.8)

print(f"Aluno: {estudante.nome}")
print(f"Notas: {estudante.notas}")
print(f"Média: {estudante.calcular_media():.2f} | {estudante.verificar_aprovacao()}")
#print(f"Situação: {estudante.verificar_aprovacao()}")
        
        