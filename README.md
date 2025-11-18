# 🔥 Lenovo Thermal Monitor
Simulador educacional de um **sistema embarcado de monitoramento térmico**.

Este projeto simula um dispositivo embarcado que:
- Lê valores de temperatura (simulados)
- Detecta níveis de alerta e emergência
- Gera logs automáticos
- Cria um relatório final de status do dispositivo
- Aplica regras simples de tomada de decisão igual a um sistema embarcado real

---

## 🧠 Objetivo do Projeto
Demonstrar conhecimentos práticos em:

- Python
- Sistemas embarcados (simulação)
- Lógica de controle térmico
- Logs e tratamento de eventos
- Estruturação de projeto
- Arquitetura limpa
- Boas práticas de código
- Pensamento voltado ao mundo de hardware e dispositivos

Este é um projeto criado com fins educacionais para entrevistas técnicas e desenvolvimento profissional.

---

## 🏗️ Arquitetura do Projeto

lenovo-thermal-monitor/
│
├── data/
│ └── temperature_samples.csv # Amostras de temperatura
│
├── logs/
│ └── device.log # Logs de funcionamento
│
├── reports/
│ └── report.json # Relatório final
│
├── src/
│ ├── sensor_simulator.py # Simula o sensor embarcado
│ ├── thermal_controller.py # Lógica de decisão
│ └── main.py # Fluxo principal
│
└── README.md

yaml
Copiar código

---

## 🔍 Como Funciona

### 1️⃣ O sensor (simulado)
O script `sensor_simulator.py` gera leituras como se fosse um sensor real embarcado em hardware.

### 2️⃣ O controlador térmico
O arquivo `thermal_controller.py` define:
- limites de temperatura
- alertas
- riscos
- mensagens
- regras de emergência

### 3️⃣ O arquivo `main.py`
É o cérebro do projeto:
- lê amostras
- aplica regras
- gera logs
- emite relatório final

---

## 🚀 Como Executar

### 1) Clonar o repositório
```bash
git clone https://github.com/BrunoApMarques/lenovo-thermal-monitor
2) Entrar na pasta
bash
Copiar código
cd lenovo-thermal-monitor
3) Executar o sistema
bash
Copiar código
python src/main.py
O script vai:

processar as leituras simuladas

imprimir alertas no console

salvar um relatório

gerar logs automáticos

📊 Exemplo de Saída
csharp
Copiar código
[INFO] Temperatura atual: 42°C — OK
[INFO] Temperatura atual: 53°C — ALERTA
[CRITICAL] Temperatura atual: 81°C — RISCO! OVERHEATING!

📝 Sobre o Projeto


Inspirado no ambiente real da Lenovo:

Data Center

Fabricação

Controle térmico de hardware

Automação de operações

Monitoramento de dispositivos

