import csv
import json
from datetime import datetime
from pathlib import Path

from sensor_simulator import TemperatureSensorSimulator
from thermal_controller import ThermalController

# Descobre o diretório base do projeto a partir deste arquivo
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
REPORTS_DIR = BASE_DIR / "reports"


def load_samples_from_csv():
    """
    Le as amostras de temperatura do arquivo CSV.
    Caso o arquivo não exista ou esteja vazio, retorna lista vazia.
    """
    path = DATA_DIR / "temperature_samples.csv"
    samples = []

    if not path.exists():
        return samples

    with path.open() as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            try:
                samples.append(int(row[0]))
            except ValueError:
                # Ignora linhas inválidas
                continue

    return samples


def log(message: str, level: str = "INFO"):
    """
    Registra uma linha de log no console e no arquivo logs/device.log.
    """
    LOGS_DIR.mkdir(exist_ok=True)
    log_path = LOGS_DIR / "device.log"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] [{level}] {message}"

    # Mostra no console
    print(line)

    # Grava no arquivo
    with log_path.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    controller = ThermalController()
    sensor = TemperatureSensorSimulator()

    # 1) Tenta carregar amostras do CSV
    samples = load_samples_from_csv()

    # Se não tiver amostras no CSV, usa o sensor simulado
    if not samples:
        samples = list(sensor.stream_temperatures(count=10, delay=0.1))

    summary = {
        "total_readings": 0,
        "normal": 0,
        "alerta": 0,
        "critico": 0,
        "emergencia": 0,
        "max_temperature": None,
        "min_temperature": None,
    }

    for temp in samples:
        level = controller.classify_temperature(temp)
        message = controller.get_message(level, temp)

        log(message, level=level.upper())

        summary["total_readings"] += 1
        summary[level] += 1

        if summary["max_temperature"] is None or temp > summary["max_temperature"]:
            summary["max_temperature"] = temp

        if summary["min_temperature"] is None or temp < summary["min_temperature"]:
            summary["min_temperature"] = temp

    # Gera relatório JSON
    REPORTS_DIR.mkdir(exist_ok=True)
    report_path = REPORTS_DIR / "report.json"
    summary["generated_at"] = datetime.now().isoformat(timespec="seconds")

    with report_path.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4, ensure_ascii=False)

    print("\nResumo final do dispositivo:")
    print(json.dumps(summary, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    main()
