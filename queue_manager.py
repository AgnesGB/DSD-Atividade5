"""
Queue manager module for the Python-based message queue system.
This module creates and manages the shared queue used by both the producer and consumer.
"""

import multiprocessing
import queue
import os
import pickle
import time

# Arquivo temporário para persistência de mensagens entre processos
TEMP_QUEUE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'temp_queue.pkl')

# Cria uma fila em memória
message_queue = multiprocessing.Queue()

# Simula um middleware de filas de mensagens compartilhado
class MessageQueue:
    def __init__(self, file_path=TEMP_QUEUE_FILE):
        self.file_path = file_path
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Garante que o arquivo de fila existe."""
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'wb') as f:
                pickle.dump([], f)
    
    def put(self, message):
        """Coloca uma mensagem na fila persistente."""
        try:
            # Lê mensagens existentes
            with open(self.file_path, 'rb') as f:
                try:
                    messages = pickle.load(f)
                except EOFError:
                    messages = []
            
            # Adiciona a nova mensagem
            messages.append(message)
            
            # Salva de volta no arquivo
            with open(self.file_path, 'wb') as f:
                pickle.dump(messages, f)
            
            # Também coloca na fila em memória para consumidores ativos
            try:
                message_queue.put(message, block=False)
            except:
                pass
            
            return True
        except Exception as e:
            print(f"Erro ao colocar mensagem na fila: {e}")
            return False
    
    def get(self, timeout=None):
        """Obtém uma mensagem da fila."""
        # Primeiro tenta a fila em memória
        try:
            return message_queue.get(block=True, timeout=0.1)
        except (queue.Empty, Exception):
            pass
        
        # Se não houver mensagens na fila em memória, tenta o arquivo
        start_time = time.time()
        while timeout is None or (time.time() - start_time) < timeout:
            try:
                # Lê mensagens existentes
                with open(self.file_path, 'rb') as f:
                    try:
                        messages = pickle.load(f)
                    except EOFError:
                        messages = []
                
                if messages:
                    # Remove e retorna a primeira mensagem
                    message = messages.pop(0)
                    
                    # Salva de volta no arquivo
                    with open(self.file_path, 'wb') as f:
                        pickle.dump(messages, f)
                    
                    return message
            except Exception as e:
                print(f"Erro ao ler mensagem da fila: {e}")
            
            # Aguarda um pouco antes de tentar novamente
            time.sleep(0.5)
            
            # Se timeout é None, continua indefinidamente
            if timeout is None:
                continue
        
        # Se chegou aqui, excedeu o timeout
        raise queue.Empty("Timeout esperando por mensagens")

# Instância global da fila de mensagens
message_queue = MessageQueue()
