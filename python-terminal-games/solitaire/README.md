# Klondike Solitaire

A complete, keyboard-friendly Klondike game rendered with Rich. It uses
Unicode suit symbols, off-white card faces, patterned blue backs, a green felt
table, and a responsive layout for narrower terminals.

## Install and launch

From the `python-terminal-games` directory:

```text
python -m pip install -r requirements.txt
python -m solitaire.main
```

You can also launch directly from the `solitaire` directory with
`python main.py`.

By default the game uses classic three-card draws. Start in draw-one mode with
`python -m solitaire.main --draw-count 1`. An optional `--seed NUMBER` makes a
shuffle repeatable.

## Play

Enter a command at the prompt:

| Command | Action |
| --- | --- |
| `d` or `draw` | Draw up to three cards, or one in draw-one mode. When stock is empty, turns the waste back into the stock. |
| `move w t3` | Move the waste top to tableau column 3. |
| `move t2 t5 3` | Move a three-card face-up sequence from column 2 to column 5. |
| `move t4 f2` | Move the top tableau card to a foundation. |
| `t3`, then `t5` | Select a source and then a destination. |
| `f` | Move the selected card, or the first available card, to its foundation. |
| `u` or `undo` | Undo the previous draw or move. |
| `r` or `restart` | Restore the current deal without reshuffling. |
| `n` or `new` | Deal a new shuffled game. Confirms before abandoning an active game. |
| `1` / `3` | Switch to one-card / three-card draws. |
| `h` or `help` | Show the in-game controls and rules. |
| `q` or `quit` | Leave the game. |

Tableau cards descend in alternating colors; only Kings can fill empty
columns. Foundations build upward by suit from Ace to King. Exposed hidden
cards flip automatically. The score, move count, and elapsed time are shown
above the board. Wins and the best winning score are stored in
`~/.local/share/python-terminal-games/solitaire.json`.

## Tests

Run the Solitaire tests from the project directory:

```text
python -m pytest solitaire/tests
```
