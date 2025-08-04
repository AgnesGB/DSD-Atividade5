"""
Configuration settings for the Python-based messaging system.
"""
# Queue name (just for identification)
QUEUE_NAME = 'python_message_queue'

# API Gateway settings
# '0.0.0.0' permite acesso de qualquer endereço IP (inclusive outros computadores na rede)
# Se você quiser limitar acesso apenas ao computador local, use '127.0.0.1'
API_HOST = '0.0.0.0'

# Porta da API Gateway - você pode mudar se a 5000 já estiver em uso
# Lembre-se de ajustar regras de firewall se mudar esta porta
API_PORT = 5000
