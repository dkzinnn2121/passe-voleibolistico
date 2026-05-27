class EstatisticasLibero:
    def __init__(self, nome):
        self.nome = nome
        self.passes = {3: 0, 2: 0, 1: 0, 0: 0}

    def registrar_passe(self, qualidade, quantidade=1):
        if qualidade in self.passes:
            self.passes[qualidade] += quantidade

    @property
    def total_passes(self):
        return sum(self.passes.values())

    @property
    def indice_eficiencia(self):
        if self.total_passes == 0:
            return 0.0
        sucessos = self.passes[3] + self.passes[2]
        return sucessos / self.total_passes

    @property
    def indice_positivo(self):
        if self.total_passes == 0:
            return 0.0
        return self.passes[3] / self.total_passes

    def exibir_relatorio(self):
        print(f"--- Relatório de Passe: {self.nome} ---")
        print(f"Total de Recepções: {self.total_passes}")
        print(f"Passe Perfeito (3): {self.passes[3]} ({self.passes[3]/self.total_passes*100:.1f}%)")
        print(f"Passe Positivo (2): {self.passes[2]} ({self.passes[2]/self.total_passes*100:.1f}%)")
        print(f"Passe Ruim (1): {self.passes[1]} ({self.passes[1]/self.total_passes*100:.1f}%)")
        print(f"Passe Errado/Ace (0): {self.passes[0]} ({self.passes[0]/self.total_passes*100:.1f}%)")
        print(f"Índice de Eficiência: {self.indice_eficiencia:.2%}")
        print("-" * 40)

# Exemplo de uso prático:
libero = EstatisticasLibero(nome="Serginho")
libero.registrar_passe(qualidade=3, quantidade=15)
libero.registrar_passe(qualidade=2, quantidade=8)
libero.registrar_passe(qualidade=1, quantidade=4)
libero.registrar_passe(qualidade=0, quantidade=2)

libero.exibir_relatorio()
