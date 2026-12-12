# Agentic tic-tac-toe

AI agents play tic-tac-toe against each other while another one commentates.
Built with [Claude Code](https://claude.com/claude-code).

![A game between two agents, with commentary](docs/game.gif)

*The animation is a rendering of a real game, with the commentary lightly edited.*

## The agents

| Role | What it does |
|---|---|
| Orchestrator | runs the turns and checks every move |
| Player (X and O) | chooses a move and writes it to the board file |
| Renderer | draws the board |
| Commentator | gets far too excited |

The board file, `games/board-<gameid>.md`, is the single source of truth.

## Run it

You need Claude Code (signed in), Bash and Python 3. It was tried on WSL.

```bash
git clone https://github.com/dariuszbz/agentic-tic-tac-toe.git
cd agentic-tic-tac-toe
./play.sh entertain   # boards and comments only
./play.sh full        # also lists each agent and tool call
```

Or start `claude` in the folder and type `/start-game entertain` or
`/start-game full`.

A game makes up to 28 agent calls, which count against your Claude usage.
`play.sh` lets Claude Code read, edit and write files without asking.
