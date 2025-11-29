# Game Protocol
# Tic-Tac-Toe için custom protocol

import json

# protocol versiyonu
PROTOCOL_VERSION = "1.0"

# default port
DEFAULT_PORT = 9999

# mesaj tipleri
MSG_HELLO = "HELLO"
MSG_WELCOME = "WELCOME"
MSG_START = "START"
MSG_MOVE = "MOVE"
MSG_STATE = "STATE"
MSG_RESULT = "RESULT"
MSG_ERROR = "ERROR"
MSG_EXIT = "EXIT"

# hata kodları
ERR_INVALID_MSG = "INVALID_MESSAGE"
ERR_ILLEGAL_MOVE = "ILLEGAL_MOVE"
ERR_NOT_YOUR_TURN = "NOT_YOUR_TURN"
ERR_GAME_FULL = "GAME_FULL"

# oyun sonuçları
RESULT_X_WIN = "X_WIN"
RESULT_O_WIN = "O_WIN"
RESULT_DRAW = "DRAW"

# oyuncu sembolleri
PLAYER_X = "X"
PLAYER_O = "O"
EMPTY = " "

def create_msg(msg_type, **kwargs):
    # mesaj oluştur
    msg = {
        "ver": PROTOCOL_VERSION,
        "type": msg_type
    }
    msg.update(kwargs)
    return msg

def encode_msg(message):
    # mesajı byte'a çevir (length prefix ile)
    data = json.dumps(message).encode('utf-8')
    length = len(data)
    return length.to_bytes(4, byteorder='big') + data

def decode_msg(sock):
    # soketten mesaj al
    try:
        # uzunluğu al
        len_bytes = sock.recv(4)
        if not len_bytes or len(len_bytes) < 4:
            return None
        
        length = int.from_bytes(len_bytes, byteorder='big')
        
        # mesajı al
        data = b''
        while len(data) < length:
            chunk = sock.recv(min(length - len(data), 4096))
            if not chunk:
                return None
            data += chunk
        
        return json.loads(data.decode('utf-8'))
    except:
        return None

def send_msg(sock, message):
    # mesaj gönder
    try:
        sock.sendall(encode_msg(message))
        return True
    except:
        return False
