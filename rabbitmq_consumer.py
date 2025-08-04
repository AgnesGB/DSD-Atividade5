"""
Consumer module for receiving messages from RabbitMQ.
"""
import pika
import json
import time
import sys
import config

def get_connection():
    """Estabelece conexão com RabbitMQ."""
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host='localhost')
        )
        return connection
    except pika.exceptions.AMQPConnectionError:
        print("❌ Erro: Não foi possível conectar ao RabbitMQ")
        print("📋 Certifique-se de que o RabbitMQ está instalado e rodando")
        return None

def process_message(ch, method, properties, body):
    """Processa uma mensagem recebida do RabbitMQ."""
    try:
        # Decodifica a mensagem JSON
        message = json.loads(body.decode('utf-8'))
        
        print(f" [x] Recebido do RabbitMQ: {message['content']}")
        print(f" [x] Timestamp: {message['timestamp']}")
        print(f" [x] ID: {message.get('id', 'N/A')}")
        
        # Simula processamento baseado no tamanho da mensagem
        processing_time = len(message['content']) * 0.01
        print(f" [x] Processando por {processing_time:.2f} segundos...")
        time.sleep(processing_time)
        
        print(f" [x] ✅ Processamento concluído!")
        
        # Confirma que a mensagem foi processada (acknowledgment)
        ch.basic_ack(delivery_tag=method.delivery_tag)
        
    except json.JSONDecodeError:
        print(f" [!] ❌ Erro: Mensagem não é um JSON válido: {body}")
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
    except Exception as e:
        print(f" [!] ❌ Erro ao processar mensagem: {e}")
        # Rejeita e recoloca na fila para reprocessamento
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

def start_consuming(queue_name=None):
    """Inicia o consumo de mensagens do RabbitMQ."""
    if queue_name is None:
        queue_name = config.QUEUE_NAME
    
    connection = get_connection()
    if not connection:
        return False
    
    try:
        channel = connection.channel()
        
        # Declara a fila (cria se não existir)
        channel.queue_declare(queue=queue_name, durable=True)
        
        # Configura QoS para processar uma mensagem por vez
        channel.basic_qos(prefetch_count=1)
        
        # Configura o callback para processar mensagens
        channel.basic_consume(
            queue=queue_name,
            on_message_callback=process_message
        )
        
        print(f' [*] 🚀 Consumer RabbitMQ iniciado!')
        print(f' [*] 📋 Fila: {queue_name}')
        print(f' [*] ⏳ Aguardando mensagens. Para sair pressione CTRL+C')
        
        # Inicia o loop de consumo
        channel.start_consuming()
        
    except KeyboardInterrupt:
        print('\n [!] 🛑 Consumer interrompido pelo usuário')
        channel.stop_consuming()
        connection.close()
    except Exception as e:
        print(f' [!] ❌ Erro no consumer: {e}')
        if connection:
            connection.close()
        return False

def start_priority_consuming():
    """Inicia consumo de fila com prioridade."""
    return start_consuming(f"{config.QUEUE_NAME}_priority")

def get_queue_info(queue_name=None):
    """Obtém informações sobre a fila."""
    if queue_name is None:
        queue_name = config.QUEUE_NAME
        
    connection = get_connection()
    if not connection:
        return None
    
    try:
        channel = connection.channel()
        method = channel.queue_declare(queue=queue_name, durable=True, passive=True)
        message_count = method.method.message_count
        consumer_count = method.method.consumer_count
        
        print(f"📊 Informações da fila '{queue_name}':")
        print(f"   📬 Mensagens na fila: {message_count}")
        print(f"   👥 Consumers ativos: {consumer_count}")
        
        connection.close()
        return {
            'queue': queue_name,
            'messages': message_count,
            'consumers': consumer_count
        }
        
    except Exception as e:
        print(f"❌ Erro ao obter informações da fila: {e}")
        if connection:
            connection.close()
        return None

if __name__ == "__main__":
    # Opções de linha de comando
    if len(sys.argv) > 1:
        if sys.argv[1] == '--info':
            get_queue_info()
        elif sys.argv[1] == '--priority':
            start_priority_consuming()
        else:
            print("Opções disponíveis:")
            print("  python rabbitmq_consumer.py          # Consumer normal")
            print("  python rabbitmq_consumer.py --info   # Informações da fila")
            print("  python rabbitmq_consumer.py --priority # Consumer de prioridade")
    else:
        start_consuming()
