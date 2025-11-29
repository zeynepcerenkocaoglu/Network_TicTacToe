# Game Protocol Specification

## Overview
Custom TCP-based protocol for Tic-Tac-Toe multiplayer game.

## Transport
- **Protocol**: TCP (reliable, ordered)
- **Port**: 9999 (default)

## Message Format

### Framing
Messages use length-prefix framing:
- 4 bytes: message length (big-endian)
- N bytes: JSON message

### Message Structure
```json
{
  "ver": "1.0",
  "type": "MESSAGE_TYPE",
  ... additional fields ...
}
```

## Message Types

### HELLO (Client → Server)
Client sends when connecting.
```json
{
  "ver": "1.0",
  "type": "HELLO",
  "nickname": "PlayerName"
}
```

### WELCOME (Server → Client)
Server responds to HELLO.
```json
{
  "ver": "1.0",
  "type": "WELCOME",
  "symbol": "X" or "O"
}
```

### START (Server → Clients)
Game starts when 2 players join.
```json
{
  "ver": "1.0",
  "type": "START",
  "first_player": "X",
  "board": [" "," "," "," "," "," "," "," "," "]
}
```

### MOVE (Client → Server)
Player makes a move.
```json
{
  "ver": "1.0",
  "type": "MOVE",
  "position": 0-8
}
```

### STATE (Server → Clients)
Board state update after each move.
```json
{
  "ver": "1.0",
  "type": "STATE",
  "board": ["X"," ","O",...],
  "next_player": "X" or "O"
}
```

### RESULT (Server → Clients)
Game over notification.
```json
{
  "ver": "1.0",
  "type": "RESULT",
  "result": "X_WIN" or "O_WIN" or "DRAW"
}
```

### ERROR (Server → Client)
Error message.
```json
{
  "ver": "1.0",
  "type": "ERROR",
  "error": "ERROR_CODE"
}
```

Error codes:
- `INVALID_MESSAGE`: Bad message format
- `ILLEGAL_MOVE`: Invalid move
- `NOT_YOUR_TURN`: Not your turn
- `GAME_FULL`: Game already has 2 players

### EXIT (Client → Server)
Client disconnecting.
```json
{
  "ver": "1.0",
  "type": "EXIT"
}
```

## Game Flow

1. Client connects and sends HELLO
2. Server responds with WELCOME and assigns X or O
3. When 2 players join, server sends START to both
4. Players take turns sending MOVE
5. Server sends STATE after each valid move
6. Server sends RESULT when game ends
7. Clients send EXIT to disconnect

## Board Positions
```
0 | 1 | 2
---------
3 | 4 | 5
---------
6 | 7 | 8
```

## Turn Rules
- X always goes first
- Server validates turn order
- Server checks move legality (empty cell)
- Server detects win/draw conditions

## Error Handling
- Invalid moves are rejected with ERROR message
- Out-of-turn moves rejected
- Disconnected player causes game termination
