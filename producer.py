"""
Producer module for sending messages to the Python-based message queue.
"""
import sys
import json
from datetime import datetime
import config
from queue_manager import message_queue

def send_message(message):
    """Send a message to the Python queue."""
    try:
        # Create message with timestamp
        message_body = {
            'content': message,
            'timestamp': datetime.now().isoformat()
        }
        
        # Publish the message
        message_queue.put(message_body)
        
        print(f" [x] Sent message: {message}")
        return True
    except Exception as e:
        print(f" [!] Error sending message: {e}")
        return False

if __name__ == "__main__":
    # Allow sending message from command line
    if len(sys.argv) > 1:
        message = ' '.join(sys.argv[1:])
        send_message(message)
    else:
        print("Usage: python producer.py <message>")
