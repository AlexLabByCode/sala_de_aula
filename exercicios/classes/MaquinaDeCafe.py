class MaquinaDeCafe:
    
    agua = 0
    poCafe = 0
    acucar = 0
    
    def __init__(self, agua:int, poCafe:int, acucar:int):
        self.agua = agua
        self.poCafe = poCafe
        self.acucar = acucar
        
    def fazerCafe(self) -> bool:
        if self.agua >= 200 and self.poCafe >= 30 and self.acucar >= 10:
            self.agua -= 200
            self.poCafe -= 30
            self.acucar -= 10
            return True
        else:
            return False
            
    def abastecerIngredientes(self, agua:int, poCafe:int, acucar:int):
        self.agua +=agua
        self.poCafe += poCafe
        self.acucar += acucar
        
maquina = MaquinaDeCafe(100,10,0)
maquina.abastecerIngredientes(100,20,10)
print("\nAbastecer Ingredientes:"
      f"\nÁgua: {maquina.agua}ml"
      f"\nPó de café: {maquina.poCafe}g"
      f"\nAçúcar: {maquina.acucar}g")
      
cafePreparado = maquina.fazerCafe()
if cafePreparado:    
    print(f"Café preparado com sucesso!")
else:
    print(f"Erro: Ingredientes insuficientes.")