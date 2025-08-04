"""
Consumer module for receiving messages from the Python-based message queue.
"""
import json
import time
import queue
import config
from queue_manager import message_queue

def process_message(message):
    """Process a received message."""
    try:
        print(f" [x] Received message: {message['content']}")
        print(f" [x] Timestamp: {message['timestamp']}")
        
        # Simulate processing time
        processing_time = len(message['content']) * 0.01
        print(f" [x] Processing message for {processing_time:.2f} seconds...")
        time.sleep(processing_time)
        
        print(f" [x] Done processing")
        return True
    except Exception as e:
        print(f" [!] Error processing message: {e}")
        return False

def start_consuming():
    """Start consuming messages from the queue."""
    try:
        print(' [*] Consumer started. Waiting for messages. To exit press CTRL+C')
        
        # Start consuming
        while True:
            try:
                # Verifica se há mensagens na fila, com timeout para permitir interrupção
                message = message_queue.get(timeout=1)
                if message:
                    process_message(message)
            except queue.Empty:
                # Se não houver mensagens, apenas continua verificando
                continue
            except KeyboardInterrupt:
                print(" [!] Consumer stopped.")
                break
            except Exception as e:
                print(f" [!] Error: {e}")
                time.sleep(1)  # Evita uso excessivo de CPU em caso de erro repetido
    except KeyboardInterrupt:
        print(" [!] Consumer stopped.")

if __name__ == "__main__":
    start_consuming()
