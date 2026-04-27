import psutil
from predictor import predict_load
from load_balancer import get_least_loaded_server

cpu = psutil.cpu_percent()
memory = psutil.virtual_memory().percent
processes = len(psutil.pids())

predicted = predict_load(cpu, memory, processes)

print(f"Predicted CPU Load: {predicted:.2f}%")

if predicted > 75:
    print("High load predicted! Redirecting tasks...")
    server = get_least_loaded_server()
    print("Assign task to:", server["name"])
else:
    print("System is stable")