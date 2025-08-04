"""
API Gateway for RabbitMQ-based messaging system.
"""
from flask import Flask, request, jsonify
import multiprocessing
import config
from rabbitmq_producer import send_message, send_message_with_priority
from rabbitmq_consumer import start_consuming, get_queue_info

app = Flask(__name__)

# Processo para o consumer
consumer_process = None

def start_consumer_process():
    """Inicia o processo consumidor RabbitMQ em background."""
    global consumer_process
    if consumer_process is None or not consumer_process.is_alive():
        consumer_process = multiprocessing.Process(target=start_consuming)
        consumer_process.daemon = True
        consumer_process.start()
        return True
    return False

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    queue_info = get_queue_info()
    
    return jsonify({
        'status': 'ok', 
        'service': 'rabbitmq-api-gateway',
        'queue_info': queue_info
    })

@app.route('/send', methods=['POST'])
def send():
    """Endpoint para enviar mensagem para RabbitMQ."""
    if not request.json or 'message' not in request.json:
        return jsonify({'error': 'No message provided'}), 400
    
    message = request.json['message']
    priority = request.json.get('priority', 0)
    
    try:
        if priority > 0:
            success = send_message_with_priority(message, priority)
        else:
            success = send_message(message)
            
        if success:
            return jsonify({
                'status': 'success', 
                'message': 'Message sent to RabbitMQ',
                'priority': priority if priority > 0 else 'normal'
            })
        else:
            return jsonify({
                'status': 'error', 
                'message': 'Failed to send message to RabbitMQ'
            }), 500
            
    except Exception as e:
        return jsonify({
            'status': 'error', 
            'message': f'Error: {str(e)}'
        }), 500

@app.route('/queue/info', methods=['GET'])
def queue_info():
    """Retorna informações sobre a fila RabbitMQ."""
    info = get_queue_info()
    if info:
        return jsonify(info)
    else:
        return jsonify({'error': 'Could not get queue information'}), 500

@app.route('/info', methods=['GET'])
def info():
    """Retorna informações sobre o API Gateway."""
    return jsonify({
        'service': 'RabbitMQ API Gateway',
        'version': '2.0',
        'message_broker': 'RabbitMQ',
        'endpoints': {
            '/health': 'Health check + queue info',
            '/send': 'Send message to RabbitMQ (POST)',
            '/queue/info': 'Get queue statistics',
            '/consumer/start': 'Start consumer process',
            '/consumer/status': 'Consumer status',
            '/info': 'Information about this service'
        },
        'queue': config.QUEUE_NAME,
        'features': [
            'Message persistence',
            'Priority queues', 
            'Acknowledgments',
            'Dead letter queues'
        ]
    })

@app.route('/consumer/start', methods=['POST'])
def start_consumer():
    """Inicia o processo consumidor."""
    if start_consumer_process():
        return jsonify({
            'status': 'success', 
            'message': 'RabbitMQ consumer process started'
        })
    else:
        return jsonify({
            'status': 'info', 
            'message': 'Consumer process already running'
        })

@app.route('/consumer/status', methods=['GET'])
def consumer_status():
    """Verifica o status do consumidor."""
    global consumer_process
    
    if consumer_process and consumer_process.is_alive():
        queue_info = get_queue_info()
        return jsonify({
            'status': 'running',
            'pid': consumer_process.pid,
            'queue_info': queue_info
        })
    else:
        return jsonify({
            'status': 'stopped',
            'queue_info': get_queue_info()
        })

# Endpoint adicional para demonstrar funcionalidades do RabbitMQ
@app.route('/send/priority', methods=['POST'])
def send_priority():
    """Endpoint específico para enviar mensagens com prioridade."""
    if not request.json or 'message' not in request.json:
        return jsonify({'error': 'No message provided'}), 400
    
    message = request.json['message']
    priority = request.json.get('priority', 5)  # Prioridade padrão 5
    
    if not isinstance(priority, int) or priority < 0 or priority > 10:
        return jsonify({'error': 'Priority must be integer between 0-10'}), 400
    
    if send_message_with_priority(message, priority):
        return jsonify({
            'status': 'success',
            'message': f'High priority message sent to RabbitMQ',
            'priority': priority
        })
    else:
        return jsonify({
            'status': 'error',
            'message': 'Failed to send priority message'
        }), 500

if __name__ == '__main__':
    print("🐰 Iniciando RabbitMQ API Gateway...")
    print("📋 Certifique-se de que o RabbitMQ está rodando!")
    print("   Windows: Baixe em https://www.rabbitmq.com/install-windows.html")
    print("   Docker: docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management")
    print()
    
    # Inicia o consumidor automaticamente
    print("🚀 Iniciando o processo consumidor RabbitMQ...")
    start_consumer_process()
    
    print(f"🌐 Iniciando API Gateway em {config.API_HOST}:{config.API_PORT}...")
    app.run(host=config.API_HOST, port=config.API_PORT, debug=True)
