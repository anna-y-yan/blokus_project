How to start game: 
  - python3 src/tui.py  ~~~ displays a 14x14 board with 2 players 
  - python3 src/tui.py -n 1 -s 5 -p 0 0   ~~~  displays a 5x5 board with 1 player and (0,0) starting position 
  - python3 src/tui.py --game=duo  ~~~  default 2-player game 
  - python3 src/tui.py --game=classic-3  ~~~  classic 3-player game

  !! If running any of these returns an error, expand terminal window size. 


Games Rules: https://en.wikipedia.org/wiki/Blokus
  - In this version, move piece with arrow keys
  - Rotate right (R key), rotate left (E key), horizontal reflection (H key)
  - Press ENTER to place a piece down 
      - if piece can't be places (invalid move) enter key will do nothing
  - Press (Q key) to retire
  - Game is over when everyone has played all pieces or retired. 
  - Scoring: 
      - Each player gets a point for every piece NOT on the board (negative score). 
      - If a player played all pieces, 15-pt bonus.
      - If last piece placed was a monomino, 24-pt bonus instead. 
      - Highest score wins. 
  
      

