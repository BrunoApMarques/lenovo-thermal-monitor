class ThermalController:
    """
    Controlador térmico responsável por analisar leituras de temperatura
    e classificar os níveis de risco conforme faixas pré-definidas.
    """

    def __init__(self):
        # Definição das faixas de alerta
        self.NORMAL_MAX = 50      # Até 50°C -> normal
        self.ALERTA_MAX = 70      # 51 a 70°C -> alerta
        self.CRITICO_MAX = 85     # 71 a 85°C -> crítico
        # Acima de 85°C -> emergência

    def classify_temperature(self, temp):
        """
        Recebe a temperatura e retorna o nível de severidade.
        """
        if temp <= self.NORMAL_MAX:
            return "normal"
        elif temp <= self.ALERTA_MAX:
            return "alerta"
        elif temp <= self.CRITICO_MAX:
            return "critico"
        else:
            return "emergencia"

    def get_message(self, level, temperature):
        """
        Retorna a mensagem correspondente ao nível de alerta.
        """
        if level == "normal":
            return f"{temperature}°C — OK"
        elif level == "alerta":
            return f"{temperature}°C — ALERTA: Temperatura acima do ideal"
        elif level == "critico":
            return f"{temperature}°C — CRÍTICO: Risco de superaquecimento"
        else:
            return f"{temperature}°C — EMERGÊNCIA: SUPER AQUECIMENTO! Ação imediata necessária!"
