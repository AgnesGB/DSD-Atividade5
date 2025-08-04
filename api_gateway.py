"""
API Gateway for the Python-based messaging system.
"""
from flask import Flask, request, jsonify
import multiprocessing
import config
from producer import send_message
from consumer import start_consuming

app = Flask(__name__)

# Processo para o consumer
consumer_process = None

def start_consumer_process():
    """Inicia o processo consumidor em background."""
    global consumer_process
    if consumer_process is None or not consumer_process.is_alive():
        consumer_process = multiprocessing.Process(target=start_consuming)
        consumer_process.daemon = True  # O processo terminará quando o programa principal terminar
        consumer_process.start()
        return True
    return False

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'ok', 'service': 'message-api-gateway'})

@app.route('/send', methods=['POST'])
def send():
    """Endpoint to send a message to the queue."""
    if not request.json or 'message' not in request.json:
        return jsonify({'error': 'No message provided'}), 400
    
    message = request.json['message']
    
    if send_message(message):
        return jsonify({'status': 'success', 'message': 'Message sent to queue'})
    else:
        return jsonify({'status': 'error', 'message': 'Failed to send message'}), 500

@app.route('/info', methods=['GET'])
def info():
    """Return information about the API Gateway."""
    return jsonify({
        'service': 'Message API Gateway',
        'version': '1.0',
        'endpoints': {
            '/health': 'Health check endpoint',
            '/send': 'Send a message to the queue (POST)',
            '/info': 'Information about this service'
        },
        'queue': config.QUEUE_NAME
    })

@app.route('/consumer/start', methods=['POST'])
def start_consumer():
    """Inicia o processo consumidor."""
    if start_consumer_process():
        return jsonify({'status': 'success', 'message': 'Consumer process started'})
    else:
        return jsonify({'status': 'info', 'message': 'Consumer process already running'})

@app.route('/consumer/status', methods=['GET'])
def consumer_status():
    """Verifica o status do consumidor."""
    if consumer_process and consumer_process.is_alive():
        return jsonify({'status': 'running'})
    else:
        return jsonify({'status': 'stopped'})

if __name__ == '__main__':
    # Inicia o consumidor automaticamente
    print("Iniciando o processo consumidor...")
    start_consumer_process()
    
    print(f"Iniciando API Gateway em {config.API_HOST}:{config.API_PORT}...")
    app.run(host=config.API_HOST, port=config.API_PORT)
