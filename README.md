AI Game Referee Chatbot
About the Project

This project is a simple AI referee chatbot that runs a Rock–Paper–Scissors–Plus game between the user and the bot.
The chatbot controls the game, checks rules, tracks scores, and clearly explains each round’s result.

The main focus of this assignment is logical reasoning, state management, and agent design, not UI or deployment.

Game Rules

The game has 3 rounds (best of 3)

Allowed moves:

    rock

    paper

    scissors

    bomb (can be used only once per player)

bomb beats all other moves

bomb vs bomb results in a draw

Invalid input wastes the round

The game automatically ends after 3 rounds

How the Chatbot Works:

The chatbot behaves like a referee and follows a fixed flow:

    Explains the rules

    Asks the user for a move

    Validates the move

    Chooses the bot’s move

    Decides the round winner using game rules

    Updates score and round count

    Ends the game after round 3 with a final result

State Management:

The game uses an explicit GameState object to store:

    Current round number

    User score and bot score

    Whether bomb is already used by each player

    Whether the game is over

This state is stored in code and updated through functions, not through prompt memory.

Tool-Based Logic :

The chatbot uses clear functions (tools) for:

    Validating user input

    Resolving the winner of each round

    Updating the game state

This ensures the logic is:

    Predictable

    Easy to explain

    Easy to extend

Design Decisions:

    Implemented as a simple CLI/chat loop

    No external APIs, databases, or UI frameworks

    Focused on correctness and clarity instead of extra features

Future Improvements

    Smarter bot strategy

    Better conversational UX

    Structured outputs for frontend integration

How to Run:

python game_referee.py

Summary:

This project demonstrates state-driven agent logic, rule enforcement, and clean separation between decision-making and state updates, following Google ADK principles.