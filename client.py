# Tic-Tac-Toe Client
# CEN437 Project 03 Part B

import socket
import threading
from protocol import *

class Client:
    def __init__(self):
        self.sock = None
        self.connected = False
        self.symbol = None
        self.board = [EMPTY] * 9
        self.current = PLAYER_X
        self.over = False
        self.running = True
        self.name = ""
    
    def connect(self, host, port=DEFAULT_PORT):
        # sunucuya bağlan
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((host, port))
            self.connected = True
            
            print(f"\nConnected to {host}:{port}")
            
            # isim al
            self.name = input("Nickname: ").strip()
            if not self.name:
                self.name = "Player"
            
            # HELLO gönder
            send_msg(self.sock, create_msg(MSG_HELLO, nickname=self.name))
            
            # WELCOME bekle
            msg = decode_msg(self.sock)
            if msg and msg['type'] == MSG_WELCOME:
                self.symbol = msg.get('symbol')
                print(f"Welcome! You are {self.symbol}")
            
            # mesaj dinleyici başlat
            t = threading.Thread(target=self.listen)
            t.daemon = True
            t.start()
            
            return True
        
        except Exception as e:
            print(f"Connection failed: {e}")
            return False
    
    def listen(self):
        # mesaj dinle
        while self.running and self.connected:
            try:
                msg = decode_msg(self.sock)
                if not msg:
                    break
                
                self.handle_msg(msg)
            except:
                break
        
        self.connected = False
    
    def handle_msg(self, msg):
        # mesajı işle
        msg_type = msg.get('type')
        
        if msg_type == MSG_START:
            print("\n" + "="*40)
            print("GAME STARTING!")
            print("="*40)
            self.board = msg.get('board', [EMPTY] * 9)
            self.show_board()
        
        elif msg_type == MSG_STATE:
            self.board = msg.get('board')
            self.current = msg.get('next_player')
            
            self.show_board()
            
            if self.current == self.symbol:
                print(f"\nYOUR TURN ({self.symbol})")
            else:
                print("\nWaiting for opponent...")
        
        elif msg_type == MSG_RESULT:
            result = msg.get('result')
            
            print("\n" + "="*40)
            print("GAME OVER!")
            print("="*40)
            
            if result == RESULT_X_WIN:
                if self.symbol == PLAYER_X:
                    print("YOU WIN!")
                else:
                    print("You lost")
            elif result == RESULT_O_WIN:
                if self.symbol == PLAYER_O:
                    print("YOU WIN!")
                else:
                    print("You lost")
            else:
                print("DRAW!")
            
            print("="*40)
            self.over = True
        
        elif msg_type == MSG_ERROR:
            error = msg.get('error')
            print(f"\nError: {error}")
    
    def show_board(self):
        # tahtayı göster
        b = self.board
        print("\n" + "="*40)
        print("BOARD")
        print("="*40)
        print(f" {b[0]} | {b[1]} | {b[2]} ")
        print("-----------")
        print(f" {b[3]} | {b[4]} | {b[5]} ")
        print("-----------")
        print(f" {b[6]} | {b[7]} | {b[8]} ")
        print("\nPositions: 0-8 (top-left to bottom-right)")
        print("="*40)
    
    def play(self):
        # oyunu oyna
        print("\nWaiting for opponent...")
        
        while not self.over and self.connected:
            if self.current == self.symbol:
                try:
                    pos = input("\nYour move (0-8): ").strip()
                    
                    if pos == 'q':
                        break
                    
                    pos = int(pos)
                    
                    if pos < 0 or pos > 8:
                        print("Invalid position!")
                        continue
                    
                    # hamleyi gönder
                    send_msg(self.sock, create_msg(MSG_MOVE, position=pos))
                
                except ValueError:
                    print("Enter a number!")
                except:
                    break
            else:
                # rakibi bekle
                import time
                time.sleep(0.5)
        
        # EXIT gönder
        send_msg(self.sock, create_msg(MSG_EXIT))
        self.sock.close()
        print("\nDisconnected")

def main():
    print("\n" + "="*40)
    print("TIC-TAC-TOE CLIENT")
    print("="*40)
    
    host = input("\nServer IP (default localhost): ").strip()
    if not host:
        host = 'localhost'
    
    client = Client()
    if client.connect(host):
        client.play()

if __name__ == "__main__":
    main()
