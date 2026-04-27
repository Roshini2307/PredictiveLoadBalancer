servers = [
    {"name": "Server1", "load": 30},
    {"name": "Server2", "load": 50},
    {"name": "Server3", "load": 20}
]

def get_least_loaded_server():
    return min(servers, key=lambda x: x['load'])