# Tic-Tac-Toe Server
# CEN437 Project 03 Part B

import socket
import threading
from game_logic import TicTacToe
from protocol import *

class GameRoom:
    def __init__(self):
        self.game = TicTacToe()
        self.players = {}  # socket: symbol
        self.names = {}    # socket: name
        self.ready = False
    
    def add_player(self, sock, name):
        # oyuncu ekle
        if len(self.players) >= 2:
            return None
        
        # ilk oyuncu X, ikinci O
        if len(self.players) == 0:
            symbol = PLAYER_X
        else:
            symbol = PLAYER_O
            self.ready = True
        
        self.players[sock] = symbol
        self.names[sock] = name
        return symbol
    
    def remove_player(self, sock):
        # oyuncu çıkar
        if sock in self.players:
            del self.players[sock]
            del self.names[sock]
            self.ready = False
    
    def get_opponent(self, sock):
        # rakip soketi
        for s in self.players:
            if s != sock:
                return s
        return None

class Server:
    def __init__(self, port=DEFAULT_PORT):
        self.port = port
        self.room = GameRoom()
        self.running = False
    
    def start(self):
        # sunucuyu başlat
        self.running = True
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind(('0.0.0.0', self.port))
        sock.listen(5)
        
        print("\n" + "="*50)
        print("TIC-TAC-TOE SERVER")
        print("="*50)
        print(f"Port: {self.port}")
        print("Waiting for players...")
        print("="*50 + "\n")
        
        try:
            while self.running:
                client_sock, addr = sock.accept()
                print(f"\nNew connection: {addr[0]}:{addr[1]}")
                
                # her client için thread
                t = threading.Thread(target=self.handle_client, args=(client_sock, addr))
                t.daemon = True
                t.start()
        
        except KeyboardInterrupt:
            print("\n\nServer stopped")
        finally:
            sock.close()
    
    def handle_client(self, sock, addr):
        # istemciyi işle
        try:
            # HELLO mesajını bekle
            msg = decode_msg(sock)
            if not msg or msg['type'] != MSG_HELLO:
                send_msg(sock, create_msg(MSG_ERROR, error=ERR_INVALID_MSG))
                sock.close()
                return
            
            name = msg.get('nickname', 'Player')
            
            # oyuncuyu ekle
            symbol = self.room.add_player(sock, name)
            
            if symbol is None:
                send_msg(sock, create_msg(MSG_ERROR, error=ERR_GAME_FULL))
                sock.close()
                return
            
            # WELCOME gönder
            send_msg(sock, create_msg(MSG_WELCOME, symbol=symbol))
            print(f"{name} joined as {symbol}")
            
            # 2 oyuncu varsa oyunu başlat
            if self.room.ready:
                print("\nGame starting!")
                for player_sock in self.room.players:
                    send_msg(player_sock, create_msg(
                        MSG_START,
                        first_player=PLAYER_X,
                        board=self.room.game.get_board()
                    ))
            
            # oyun döngüsü
            while self.running:
                msg = decode_msg(sock)
                if not msg:
                    break
                
                if msg['type'] == MSG_MOVE:
                    # hamleyi işle
                    pos = msg.get('position')
                    player = self.room.players[sock]
                    
                    # sıra kontrolü
                    if player != self.room.game.current:
                        send_msg(sock, create_msg(MSG_ERROR, error=ERR_NOT_YOUR_TURN))
                        continue
                    
                    # hamleyi yap
                    if self.room.game.make_move(pos, player):
                        # her iki oyuncuya STATE gönder
                        state_msg = create_msg(
                            MSG_STATE,
                            board=self.room.game.get_board(),
                            next_player=self.room.game.current
                        )
                        
                        for p_sock in self.room.players:
                            send_msg(p_sock, state_msg)
                        
                        # oyun bitti mi
                        if self.room.game.over:
                            result = self.room.game.get_result()
                            result_msg = create_msg(MSG_RESULT, result=result)
                            
                            for p_sock in self.room.players:
                                send_msg(p_sock, result_msg)
                            
                            print(f"\nGame over: {result}")
                    else:
                        send_msg(sock, create_msg(MSG_ERROR, error=ERR_ILLEGAL_MOVE))
                
                elif msg['type'] == MSG_EXIT:
                    break
        
        except Exception as e:
            print(f"Error: {e}")
        
        finally:
            self.room.remove_player(sock)
            sock.close()
            print(f"Player disconnected: {addr[0]}:{addr[1]}")

if __name__ == "__main__":
    server = Server()
    server.start()
