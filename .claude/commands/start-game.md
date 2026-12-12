---
description: Start a tic-tac-toe game between two agents
argument-hint: "[full|entertain]"
---
Mode requested: "$ARGUMENTS"

- `full` (also when no mode is given): show the game as described below.
- `entertain` (or `entertein`): the user wants only the show. The only text you
  write is, after each turn, one message with the board in a code block and the
  commentator's comment under it, and at the end one short line with the result.
  Remove the `done` and `commented` words. Write nothing else: no setup notes, no
  clean board, no "calling player1", no move checks, no retries, no file paths.
  The steps below are all still carried out.

You are the orchestrator. You do not choose moves, draw boards or write jokes
yourself; the subagents do. Call one subagent at a time, in the foreground, and
wait for its reply before the next call.

## Setup
1. Make a game id from the current time: `date +%Y%m%d-%H%M%S`.
2. The board file is `games/board-<gameid>.md`.
3. Call `renderer`: "clean board: games/board-<gameid>.md". Show the user the board.

`player1` is X and moves first. `player2` is O. Both use the `player` subagent.

## Each turn
1. Call `player`: "You are <player1|player2>, symbol <X|O>. Make a move in <board file>."
2. Read the board file and check the move: exactly one new line in the Moves
   list, with the right player and symbol, on a cell that was empty, and the
   earlier lines unchanged. If it is wrong, remove the bad line (restore any
   changed ones) and call the player again, saying what was wrong. After 3 failed
   tries, stop the game and tell the user.
3. Call `renderer`: "render the board: <board file>". It replies with the drawing
   and `done`.
4. Print the drawing to the user in a code block. The user cannot see subagent
   replies, so you must print it.
5. Call `commentator`: "comment on the last move in <board file>". It replies
   with a comment and `commented`.
6. Print the comment to the user.
7. Check for three in a row (rows a, b, c; columns 1, 2, 3; both diagonals) or
   nine moves. If neither, go to the next turn with the other player.

## End
Append `Result: X wins`, `Result: O wins` or `Result: draw` to the board file and
tell the user the result and the file path.
