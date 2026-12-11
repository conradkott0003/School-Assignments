"""Code was created with the help of the following references
Playlist used to learn Tkinter. A lot of videos but extremely informative
Elder, J. (2019). Tkinter GUI for Python playlist. Retrieved from Youtube:
    https://www.youtube.com/playlist?list=PLCC34OHNcOtoC6GglhF3ncJ5rLwQrLGnV
Elder, J. (2025, May 28). Build Space Invaders With Tkinter! - Tkinter.com. Retrieved from Youtube:
    https://www.youtube.com/watch?v=7WSKKN-Lhyg&t=2s
Elder, J. (2025, June 05). Space Invaders Part 2! - Tkinter.com. Retrieved from Youtube:
    https://www.youtube.com/watch?v=dNDLU_JOTSk&t=9s
Python Software Foundation. (2026, December 06). tkinter — Python interface to Tcl/Tk. Retrieved from python.org:
    https://docs.python.org/3/library/tkinter.html#tkinter.Canvas
"""
import tkinter as tk
import random

#Setting up the game as a class
class BallCatchGame:
    #Setting up initial attributes of the game.
    def __init__(self, root):
        #Initial set up of game information
        self.root = root
        self.root.title("Catch the Ball")
        self.score = 0
        self.game_started = False
        self.game_over = False
        self.game_over_text = None
        self.reset_btn_window = None
        self.status_text = None

        #Speed settings
        #Moves down 7 pixels each tick
        self.base_fall_speed = 7
        self.fall_speed = self.base_fall_speed
        #Every 30 milliseconds the ball moves
        self.base_tick_ms = 30
        self.tick_ms = self.base_tick_ms

        #Window size using canvas as the basis of the game background
        self.canvas = tk.Canvas(root, width=400, height=500, bg="black")
        self.canvas.pack()

        #Score counter on left side of window
        self.score_text = self.canvas.create_text(
            50, 20, text="Score: 0", fill="white", font=("Arial", 12)
        )
        #Speed text on right side of window
        self.speed_text = self.canvas.create_text(
            340, 20, text="Speed: 1.0x", fill="white", font=("Arial", 11)
        )
        #Catch paddle rectangular shape (x1, y1, x2, y2)
        self.paddle = self.canvas.create_rectangle(
            160, 460, 240, 480, fill="grey", outline=""
        )
        #Ball starting position
        self.item = self.create_ball()

        #Catch paddle keyboard keys to move left and right in the window
        self.root.bind("<Left>", lambda e: self.move_paddle(-25))
        self.root.bind("<Right>", lambda e: self.move_paddle(25))

        #Title of the game
        self.title_text = self.canvas.create_text(
            200,
            195,
            text="Catch the Ball",
            fill="white",
            font=("Arial", 24, "bold"),
        )

        #Game start button information
        start_button = tk.Button(
            self.root,
            text="Start Game",
            font=("Arial", 13, "bold"),
            bg="green",
            fg="white",
            padx=14,
            pady=6,
            command=self.start_game,
        )
        #Start button window
        self.start_btn_window = self.canvas.create_window(
            200, 260, window=start_button
        )
    #Start of program once start button is clicked on
    def start_game(self):
        if self.game_started:
            return
        self.game_started = True

        #remove title screen information
        if self.title_text:
            self.canvas.delete(self.title_text)
            self.title_text = None
        #remove start button
        if self.start_btn_window:
            self.canvas.delete(self.start_btn_window)
            self.start_btn_window = None

        self.update_game()

    #Create ball that drops from the top
    def create_ball(self):
        #using random to have ball start in different positions
        x = random.randint(20, 360)
        return self.canvas.create_oval(x, 0, x + 20, 20, fill="yellow", outline="")

    #defining paddle movement area to stop in canvas window
    def move_paddle(self, dx):
        if self.game_started and not self.game_over:
            coords = self.canvas.coords(self.paddle)
            if 0 <= coords[0] + dx and coords[2] + dx <= 400:
                self.canvas.move(self.paddle, dx, 0)

    #Increasing speed over time to make the game more difficult
    def update_speed(self):
        #Every 10 points increases ball drop speed
        tiers = self.score // 10
        #Increase fall pixel
        self.fall_speed = self.base_fall_speed + (tiers * 2)
        #Increasing milliseconds of each tick
        self.tick_ms = max(12, self.base_tick_ms - (tiers * 2))
        #Updating Speed banner
        multiplier = self.fall_speed / self.base_fall_speed
        self.canvas.itemconfig(self.speed_text, text=f"Speed: {multiplier:.1f}x")

        #Set up faster_banner to show when score hits any multiple of 10
        if self.score > 0 and self.score % 10 == 0:
            self.show_faster_banner()

    def show_faster_banner(self):
        if self.status_text:
            self.canvas.delete(self.status_text)
        self.status_text = self.canvas.create_text(
            200,
            120,
            text="Faster!",
            fill="yellow",
            font=("Arial", 16, "bold"),
        )
        #Clearing the Faster text after 800 milliseconds
        self.root.after(800, self.clear_faster_banner)

    #clear faster banner
    def clear_faster_banner(self):
        if self.status_text:
            self.canvas.delete(self.status_text)
            self.status_text = None
    #reset game once button is clicked clearing the game over screen
    def reset_game(self):
        if self.game_over_text:
            self.canvas.delete(self.game_over_text)
            self.game_over_text = None
        if self.reset_btn_window:
            self.canvas.delete(self.reset_btn_window)
            self.reset_btn_window = None
        self.clear_faster_banner()
        self.score = 0
        self.game_started = True
        self.game_over = False
        self.fall_speed = self.base_fall_speed
        self.tick_ms = self.base_tick_ms
        self.canvas.itemconfig(self.score_text, text="Score: 0")
        self.canvas.itemconfig(self.speed_text, text="Speed: 1.0x")
        self.canvas.coords(self.paddle, 160, 460, 240, 480)

        self.canvas.delete(self.item)
        self.item = self.create_ball()

        self.update_game()

    def update_game(self):
        if not self.game_started or self.game_over:
            return

        self.canvas.move(self.item, 0, self.fall_speed)
        item_coords = self.canvas.coords(self.item)
        paddle_coords = self.canvas.coords(self.paddle)

        # Check if ball hits paddle using square position list (x1, y1, x2, y2) vs ball position list
        if (
            item_coords[2] >= paddle_coords[0]
            and item_coords[0] <= paddle_coords[2]
            and item_coords[3] >= paddle_coords[1]
            and item_coords[1] <= paddle_coords[3]
        ):
            #increase score on contact
            self.score += 1
            #update score text
            self.canvas.itemconfig(self.score_text, text=f"Score: {self.score}")
            #check if speed needs to be increased
            self.update_speed()
            self.canvas.delete(self.item)
            self.item = self.create_ball()

        # Check if ball hits the bottom of the canvas
        elif item_coords[3] > 500:
            self.game_over = True
            self.clear_faster_banner()
            #Game over text
            self.game_over_text = self.canvas.create_text(
                200,
                220,
                text=f"Game Over!\nScore: {self.score}",
                fill="red",
                font=("Arial", 22),
                justify="center",
            )
            #reset button information
            reset_button = tk.Button(
                self.root,
                text="Play Again",
                font=("Arial", 12, "bold"),
                bg="grey",
                fg="white",
                command=self.reset_game,
            )
            #reset button window
            self.reset_btn_window = self.canvas.create_window(
                200, 300, window=reset_button
            )
            return
        #sets up loop for the game to repeat and continue 
        self.root.after(self.tick_ms, self.update_game)


root = tk.Tk()
game = BallCatchGame(root)
root.mainloop()