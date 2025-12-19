# bidding_project
🔨 Secret Auction Program<br>
A Python-based "Blind Auction" game. This program allows multiple users to bid on an item.<br> The screen clears after every bid to keep amounts secret, and the program automatically calculates the highest bidder at the end.
<br>
📖 Description<br>
This project creates a silent auction experience in the command line. It uses a while loop to <br>collect names and bid amounts from multiple users and stores them in a Python Dictionary. <br>
once all users have placed their bids, the program logic traverses the dictionary to find the key <br>(name) associated with the maximum value (highest bid).
<br>
I built this to practice:<br>

Python Dictionaries (Key-Value pairs).<br>

While Loops for continuous user input.<br>

The max() function with key arguments.<br>

Screen Clearing (simulated) to maintain secrecy.<br>

🎮 How to Play<br>
Run the program.<br>
<br>
The first user enters their Name and Bid Price.<br>

The program asks if there are other bidders.<br>

Type y for Yes.<br>

Type n for No.<br>

If y is selected, the screen "clears" (scrolls down) so the next person cannot see the previous bid.<br>

Once everyone has bid (selecting n), the program announces the Winner and the Highest Bid.<br>