"""
Producer module for sending messages to RabbitMQ.
"""
import pika
import json
import sys
from datetime import datetime
import config

def get_connection():
    """Estabelece conexão com RabbitMQ."""
    try:
        # Conecta ao RabbitMQ local (padrão: localhost:5672)
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host='localhost')
        )
        return connection
    except pika.exceptions.AMQPConnectionError:
        print("❌ Erro: Não foi possível conectar ao RabbitMQ")
        print("📋 Certifique-se de que o RabbitMQ está instalado e rodando:")
        print("   Windows: https://www.rabbitmq.com/install-windows.html")
        print("   Ou use Docker: docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management")
        return None

def send_message(message):
    """Envia uma mensagem para a fila RabbitMQ."""
    connection = get_connection()
    if not connection:
        return False
    
    try:
        channel = connection.channel()
        
        # Declara a fila (cria se não existir)
        channel.queue_declare(queue=config.QUEUE_NAME, durable=True)
        
        # Cria o corpo da mensagem
        message_body = {
            'content': message,
            'timestamp': datetime.now().isoformat(),
            'id': int(datetime.now().timestamp() * 1000)  # ID único baseado no timestamp
        }
        
        # Publica a mensagem
        channel.basic_publish(
            exchange='',
            routing_key=config.QUEUE_NAME,
            body=json.dumps(message_body),
            properties=pika.BasicProperties(
                delivery_mode=2,  # Torna a mensagem persistente
            )
        )
        
        print(f" [x] Sent to RabbitMQ: {message}")
        connection.close()
        return True
        
    except Exception as e:
        print(f" [!] Erro ao enviar mensagem: {e}")
        if connection:
            connection.close()
        return False

def send_message_with_priority(message, priority=0):
    """Envia uma mensagem com prioridade para RabbitMQ."""
    connection = get_connection()
    if not connection:
        return False
    
    try:
        channel = connection.channel()
        
        # Declara a fila com suporte a prioridade
        channel.queue_declare(
            queue=f"{config.QUEUE_NAME}_priority", 
            durable=True,
            arguments={'x-max-priority': 10}
        )
        
        message_body = {
            'content': message,
            'timestamp': datetime.now().isoformat(),
            'priority': priority,
            'id': int(datetime.now().timestamp() * 1000)
        }
        
        channel.basic_publish(
            exchange='',
            routing_key=f"{config.QUEUE_NAME}_priority",
            body=json.dumps(message_body),
            properties=pika.BasicProperties(
                delivery_mode=2,
                priority=priority
            )
        )
        
        print(f" [x] Sent to RabbitMQ with priority {priority}: {message}")
        connection.close()
        return True
        
    except Exception as e:
        print(f" [!] Erro ao enviar mensagem com prioridade: {e}")
        if connection:
            connection.close()
        return False

if __name__ == "__main__":
    # Permite enviar mensagem pela linha de comando
    if len(sys.argv) > 1:
        message = ' '.join(sys.argv[1:])
        
        # Verifica se tem prioridade especificada
        if len(sys.argv) > 2 and sys.argv[-1].startswith('--priority='):
            priority = int(sys.argv[-1].split('=')[1])
            message = ' '.join(sys.argv[1:-1])
            send_message_with_priority(message, priority)
        else:
            send_message(message)
    else:
        print("Uso: python rabbitmq_producer.py <mensagem>")
        print("Ou: python rabbitmq_producer.py <mensagem> --priority=5")
