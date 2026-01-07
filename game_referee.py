from dataclasses import dataclass

@dataclass
class GameState:
    round_number: int = 1
    user_score: int = 0
    bot_score: int = 0
    user_bomb_used: bool = False
    bot_bomb_used: bool = False
    game_over: bool = False
    phase: str = "INIT"   # INIT | AWAITING_MOVE | RESOLVING | GAME_OVER

# Define Tools
# Validate Move

VALID_MOVES = {"rock", "paper", "scissors", "bomb"}

def validate_move(move: str, bomb_used: bool):
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return False, "Invalid move. This round is wasted."

    if move == "bomb" and bomb_used:
        return False, "Bomb already used. This round is wasted."

    return True, move

# """Resolve Round Logic"""

def resolve_round(user_move: str, bot_move: str):
    if user_move == bot_move:
        return "draw", "Both chose the same move."

    if user_move == "bomb" and bot_move == "bomb":
        return "draw", "Both used bomb."

    if user_move == "bomb":
        return "user", "Bomb beats all moves."

    if bot_move == "bomb":
        return "bot", "Bot used bomb."

    winning_cases = {
        ("rock", "scissors"),
        ("scissors", "paper"),
        ("paper", "rock"),
    }

    if (user_move, bot_move) in winning_cases:
        return "user", f"{user_move} beats {bot_move}."
    else:
        return "bot", f"{bot_move} beats {user_move}."

# """Update Game State"""

def update_game_state(state: GameState, winner: str, user_move: str, bot_move: str):
    if user_move == "bomb":
        state.user_bomb_used = True
    if bot_move == "bomb":
        state.bot_bomb_used = True

    if winner == "user":
        state.user_score += 1
    elif winner == "bot":
        state.bot_score += 1

    if state.round_number >= 3:
        state.game_over = True
    else:
        state.round_number += 1

    return state

# """Agent Loop"""

import random

def bot_move_choice(state: GameState):
    moves = ["rock", "paper", "scissors"]
    if not state.bot_bomb_used:
        moves.append("bomb")
    return random.choice(moves)

def play_game():
    state = GameState()

    print(
        "Rules:\n"
        "1. Best of 3 rounds\n"
        "2. Moves: rock, paper, scissors, bomb (once)\n"
        "3. Bomb beats all\n"
        "4. Invalid input wastes the round\n"
    )
    state.phase = "AWAITING_MOVE"

    while not state.game_over:
        if state.phase != "AWAITING_MOVE":
            continue

        print(f"\nRound {state.round_number}")
        user_input = input("Your move: ")
        state.phase = "RESOLVING"

        valid, user_move = validate_move(user_input, state.user_bomb_used)
        bot_move = bot_move_choice(state)

        if not valid:
          print(user_move)
          state.round_number += 1

          if state.round_number > 3:
              state.game_over = True
              state.phase = "GAME_OVER"
          else:
              state.phase = "AWAITING_MOVE"
          continue

        winner, explanation = resolve_round(user_move, bot_move)
        state = update_game_state(state, winner, user_move, bot_move)

        if state.game_over:
            state.phase = "GAME_OVER"
        else:
            state.phase = "AWAITING_MOVE"

        print(f"You played: {user_move}")
        print(f"Bot played: {bot_move}")
        print(f"Result: {winner.upper()} — {explanation}")
        print(f"Score → You: {state.user_score}, Bot: {state.bot_score}")

    state.phase = "GAME_OVER"
    print("\nGame Over!")

    if state.user_score > state.bot_score:
        print("Final Result: YOU WIN ")
    elif state.bot_score > state.user_score:
        print("Final Result: BOT WINS")
    else:
        print("Final Result: DRAW ")

if __name__ == "__main__":
    play_game()

