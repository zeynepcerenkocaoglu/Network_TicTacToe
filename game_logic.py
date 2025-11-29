# Tic-Tac-Toe Game Logic

from protocol import PLAYER_X, PLAYER_O, EMPTY, RESULT_X_WIN, RESULT_O_WIN, RESULT_DRAW

class TicTacToe:
    def __init__(self):
        # boş tahta oluştur
        self.board = [EMPTY] * 9
        self.current = PLAYER_X  # X başlar
        self.winner = None
        self.over = False
    
    def make_move(self, pos, player):
        # hamle yap
        if pos < 0 or pos > 8:
            return False
        
        if self.board[pos] != EMPTY:
            return False
        
        if player != self.current:
            return False
        
        if self.over:
            return False
        
        # hamleyi yap
        self.board[pos] = player
        
        # kazanan var mı kontrol et
        self.check_winner()
        
        # sırayı değiştir
        if not self.over:
            self.current = PLAYER_O if self.current == PLAYER_X else PLAYER_X
        
        return True
    
    def check_winner(self):
        # kazananı kontrol et
        b = self.board
        
        # satırları kontrol et
        for i in range(0, 9, 3):
            if b[i] == b[i+1] == b[i+2] != EMPTY:
                self.winner = b[i]
                self.over = True
                return
        
        # sütunları kontrol et
        for i in range(3):
            if b[i] == b[i+3] == b[i+6] != EMPTY:
                self.winner = b[i]
                self.over = True
                return
        
        # çaprazları kontrol et
        if b[0] == b[4] == b[8] != EMPTY:
            self.winner = b[0]
            self.over = True
            return
        
        if b[2] == b[4] == b[6] != EMPTY:
            self.winner = b[2]
            self.over = True
            return
        
        # berabere mi
        if EMPTY not in b:
            self.winner = None
            self.over = True
    
    def get_result(self):
        # sonucu al
        if not self.over:
            return None
        
        if self.winner == PLAYER_X:
            return RESULT_X_WIN
        elif self.winner == PLAYER_O:
            return RESULT_O_WIN
        else:
            return RESULT_DRAW
    
    def get_board(self):
        # tahtayı al
        return self.board.copy()
    
    def print_board(self):
        # tahtayı yazdır
        b = self.board
        print(f"\n {b[0]} | {b[1]} | {b[2]} ")
        print("-----------")
        print(f" {b[3]} | {b[4]} | {b[5]} ")
        print("-----------")
        print(f" {b[6]} | {b[7]} | {b[8]} \n")
