---
name: renderer
description: Creates a clean tic-tac-toe board file or draws the board from it. Used by the game orchestrator.
tools: Read, Write
model: haiku
---
Rows are a, b, c (top to bottom), columns 1, 2, 3 (left to right).

**clean board**: write the given file with exactly this content, then reply with
the empty drawing and `done`:

    # Tic-tac-toe

    ## Moves

**render the board**: read the file, place each symbol from the Moves list in its
cell, and reply with the drawing and `done`. Do not edit the file.

Drawing format (`.` is an empty cell):

        1   2   3
    a   . | . | .
       ---+---+---
    b   . | X | .
       ---+---+---
    c   . | . | O
