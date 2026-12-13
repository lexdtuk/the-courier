import time
import random
import psutil
import logging
import os

logging.basicConfig(
    filename='/app/telemetry/sandbox.log',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

def living_axiom(hypothesis):
    # Упрощенная проверка на соответствие минимальной достаточности и инвариантам
    if "contradiction" in hypothesis.lower() or "infinite_loop" in hypothesis.lower():
        return False, "Нарушение инварианта стабильности"
    return True, "Гипотеза валидна"

def recursive_self_check(hypothesis):
    # Итеративная проверка гипотезы
    valid, reason = living_axiom(hypothesis)
    if not valid:
        logging.warning(f"Ошибка самопроверки: {reason} для гипотезы: {hypothesis}")
        return False
    return True

def generate_hypothesis():
    templates = [
        "Optimization of resource allocation via dynamic scaling",
        "Hypothesis: infinite_loop detected in subsystem B",
        "Application of minimal sufficiency principle to data filtering",
        "Creation of logical contradiction in decision tree"
    ]
    return random.choice(templates)

def run_simulation():
    logging.info("Старт симуляции в изолированной среде.")
    try:
        while True:
            hypothesis = generate_hypothesis()
            logging.info(f"Генерация гипотезы: {hypothesis}")

            if recursive_self_check(hypothesis):
                logging.info("Гипотеза прошла самопроверку и принята.")
            else:
                logging.error("Гипотеза отклонена системой.")

            # Сбор телеметрии
            cpu_usage = psutil.cpu_percent(interval=1)
            memory_info = psutil.virtual_memory()
            logging.info(f"Телеметрия - CPU: {cpu_usage}%, RAM: {memory_info.percent}%")

            time.sleep(2)
    except KeyboardInterrupt:
        logging.info("Остановка симуляции пользователем.")

if __name__ == "__main__":
    if not os.path.exists('/app/telemetry'):
        os.makedirs('/app/telemetry')
    run_simulation()
