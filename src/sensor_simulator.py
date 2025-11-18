import random
import time

class TemperatureSensorSimulator:
    """
    Simula um sensor de temperatura embarcado em hardware Lenovo.
    Gera leituras aleatórias dentro de um intervalo definido.
    """

    def __init__(self, min_temp=30, max_temp=95):
        self.min_temp = min_temp
        self.max_temp = max_temp

    def read_temperature(self):
        """
        Retorna uma leitura aleatória simulando a captura real de temperatura.
        """
        return random.randint(self.min_temp, self.max_temp)

    def stream_temperatures(self, count=10, delay=0.5):
        """
        Gera várias leituras em sequência (como um sensor enviando dados em tempo real).
        """
        for _ in range(count):
            temp = self.read_temperature()
            time.sleep(delay)
            yield temp
