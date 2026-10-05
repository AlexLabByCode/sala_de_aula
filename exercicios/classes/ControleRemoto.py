class ControleRemoto:
    
    tvLigada = False
    canalAtual = 0
    volume = 10
    
    def __init__(self):
        self.tvLigada = False
        self.canalAtual = 0
        self.volume = 10
        
    def ligar_desligar(self):
        if self.tvLigada == False:
           self.tvLigada = True
           print("A TV foi ligada.")
        else:
           self.tvLigada = False
           print("A TV foi desligada.")
           
    def aumentar_volume(self):
        if self.tvLigada == True:
           self.volume += 1
           print(f"Volume: {self.volume}")
        else:
           print("\nA TV está desligada.")
            
    def mudar_canal(self, canal):
        if self.tvLigada == True:
           self.canalAtual = canal
           print(f"Canal: {self.canalAtual}")
        else:
           print("A TV está desligada.")
            
controle = ControleRemoto()
controle.aumentar_volume()
controle.ligar_desligar()
controle.aumentar_volume()
controle.aumentar_volume()
controle.aumentar_volume()
controle.mudar_canal(7)
controle.ligar_desligar()
controle.mudar_canal(5)