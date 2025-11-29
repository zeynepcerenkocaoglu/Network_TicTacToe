# CEN437 Network Programming - Project 03 Part B

**Student:**ZeyneP Ceren Kocaoğlu
**ID:** 2021555041

---

## 🎮 Project Overview

For Part B, I built a multiplayer Tic-Tac-Toe game that works over a network! Two players can connect to a server and play against each other in real-time. 

## 🎯 How It Works

The game uses a **client-server architecture**:

- **Server:** Manages the game room, validates moves, checks for winners, and makes sure players take turns correctly
- **Client:** Connects to the server, displays the game board, and sends the player's moves

Everything communicates using my custom protocol over TCP. I chose TCP because it's reliable - I don't want moves getting lost!

## 📡 The Protocol

I designed a custom application-layer protocol for this game. Here's how it works:

### Message Format
Each message has two parts:
1. **Length prefix** (4 bytes): tells how long the message is
2. **JSON data** (variable length): the actual message

Example message:
```json
{
  "ver": "1.0",
  "type": "MOVE",
  "position": 4
}
```

### Key Message Types
- **HELLO**: Client introduces itself with a nickname
- **WELCOME**: Server responds and assigns X or O
- **START**: Server tells both players the game is starting
- **MOVE**: Player makes a move (position 0-8)
- **STATE**: Server updates everyone with new board state
- **RESULT**: Server announces winner or draw
- **ERROR**: Server tells client something went wrong

Check out `PROTOCOL.md` for all the details!

## 💾 Files Explained

- **`server.py`** - The game server that manages everything
- **`client.py`** - The client players use to connect and play
- **`protocol.py`** - My protocol implementation (encoding/decoding messages)
- **`game_logic.py`** - The actual Tic-Tac-Toe rules and win detection
- **`PROTOCOL.md`** - Full protocol specification
- **`README.md`** - You're reading it!

## 🚀 How to Run

### Step 1: Start the Server

First, start the server on one computer:

```bash
python server.py
```

The server will start listening on port 9999. You'll see something like:
```
==================================================
TIC-TAC-TOE SERVER
==================================================
Port: 9999
Waiting for players...
==================================================
```

### Step 2: Connect Players

Now open two separate terminals (or use two different computers) and run:

```bash
python client.py
```

Each client will ask for:
1. Server IP address (use `localhost` if on same machine)
2. Your nickname

### Step 3: Play!

Once both players connect, the game starts automatically!

**Board positions:**
```
0 | 1 | 2
---------
3 | 4 | 5
---------
6 | 7 | 8
```

When it's your turn, just type the position number (0-8) and press Enter.

## 🎲 Game Rules

1. X always goes first
2. Players take turns placing their symbol
3. First player to get 3 in a row (horizontal, vertical, or diagonal) wins
4. If all 9 squares are filled with no winner, it's a draw
5. You can't place on an already filled square
6. You can't move when it's not your turn

The server validates everything, so no cheating! 😉

## 🔧 Technical Details

### Why I Made Certain Choices:

**TCP vs UDP:**  
I went with TCP because moves need to arrive in order and nothing should get lost. UDP would be faster but too risky for a turn-based game.

**JSON for Messages:**  
I used JSON because it's easy to read and debug. I could've used binary but JSON made development much easier.

**Threading:**  
The client uses a separate thread to listen for messages from the server. This way the player can see updates immediately while still being able to input their move.

**Length Prefix:**  
This solves the TCP message boundary problem. Without it, I wouldn't know where one message ends and another begins.

## 🐛 Error Handling

The protocol handles these errors:

- **ILLEGAL_MOVE**: Trying to place on filled square
- **NOT_YOUR_TURN**: Moving when it's not your turn  
- **GAME_FULL**: Trying to join when 2 players already in
- **INVALID_MESSAGE**: Malformed protocol message

When an error happens, the server sends an ERROR message and the client displays it.

## ⚠️ Limitations & Known Issues

1. **No reconnection:** If a player disconnects, the game ends. I didn't implement reconnection because that would be pretty complex.

2. **Single game room:** The server only supports one game at a time. Multiple rooms would need more complex room management.

3. **No spectators:** You can only connect if you're one of the two players.

4. **No rematch:** After a game ends, you have to restart everything. A rematch feature would be nice to add!

5. **Port hardcoded:** The port 9999 is fixed. Should probably make it configurable.

## 🧪 Testing

To test this properly:

1. **Local test:** Run server + 2 clients on localhost
2. **Network test:** Run server on one computer, clients on others
3. **Error test:** Try illegal moves, wrong turns, etc.
4. **Win conditions:** Test all winning patterns (rows, columns, diagonals)
5. **Draw test:** Fill the board without a winner


