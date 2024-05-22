# CMSC 14200 Course Project

Team members:
- TUI: Anna Yan (annayan)
- QA: Shulin Yan (shuliny)
- GUI: Mona Mao (xuanhui)
- Bot: Harry Guo (harryguo)

##Improvements:

###Game Logic
This component received two N scores in Milestone 2.
1) Issue with Game Over. We've modified the code to include the last condition,
where all active players (with remaining shapes) have retired. It's in 
blokus.py, from line 154 to 164.
2) Missing type annotations for new functions/methods/attributes. We've added
the type annotations for the init function. It's in blokus.py, from line 18 to
24.

###GUI
1) Running python3 src/{g,t}ui.py 20 doesn’t correctly 
display the board, start positions, and initial randomly selected piece. 
The issue is I didn't add start positions. I have added start positions 
for the gui.py {int} case.please refer to line 344-355. 

2)Same as previous but for python3 src/{g,t}ui.py mono. I mistakenly wrote 
size = 14 instead of 11. Already fixed. Please see line 336-339

###TUI
This component received two S scores in Milestone 2.

###Bot
This component received two S scores in Milestone 2.

###QA
This component received two S scores in Milestone 2.
