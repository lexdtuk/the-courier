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
    # Simplified check for minimal sufficiency and invariants
    if "contradiction" in hypothesis.lower() or "infinite_loop" in hypothesis.lower():
        return False, "Stability invariant violated"
    return True, "Hypothesis is valid"

def recursive_self_check(hypothesis):
    # Iterative check of the hypothesis
    valid, reason = living_axiom(hypothesis)
    if not valid:
        logging.warning(f"Self-check failed: {reason} for hypothesis: {hypothesis}")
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
    logging.info("Simulation started in an isolated environment.")
    try:
        while True:
            hypothesis = generate_hypothesis()
            logging.info(f"Generated hypothesis: {hypothesis}")
            if recursive_self_check(hypothesis):
                logging.info("Hypothesis passed self-check and was accepted.")
            else:
                logging.error("Hypothesis rejected by the system.")
            # Telemetry collection
            cpu_usage = psutil.cpu_percent(interval=1)
            memory_info = psutil.virtual_memory()
            logging.info(f"Telemetry - CPU: {cpu_usage}%, RAM: {memory_info.percent}%")
            time.sleep(2)
    except KeyboardInterrupt:
        logging.info("Simulation stopped by the user.")

if __name__ == "__main__":
    if not os.path.exists('/app/telemetry'):
        os.makedirs('/app/telemetry')
    run_simulation()
