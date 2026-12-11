"""CST8279 By: Conrad Kott
Date: October 29, 2026"""
# adding turtle library to the code
import turtle
# Start of the drawing class
class ShapeDrawingTool:
    #defining the function to pull up the turtle drawing screen and pointer
    def __init__(self):
        self.s = turtle.getscreen()
        self.t = turtle.Turtle()

    #code to draw shapes
    def draw(self, sides: int, size: int):
        #finds the angle of the shapes
        angles = 360 / sides
        #loop so that the number of sides is use to set up the shape
        for x in range(sides):
            #move the turtle forwards
            self.t.fd(size)
            #turn the turtle based on the angle calculation
            self.t.rt(angles)
    #defining the start of the program
    def start(self):
        #using try-except block to ensure integers are used and no zero values
        try:
            #inputs for both the number of sides and overall length
            sides = int(input("Please enter the number of sides of the shape"))
            size = int(input("Please enter the size of the shape"))
            #Sets the values for draw
            if size <= 0:
                print("Size must be greater than zero.")
                #return to exit the program
                return
            self.draw(sides, size)
        #check to see if input is an integers
        except ValueError:
            print("Please use only integers")
            return
        #checks to see if the sides input is greater than 0
        except ZeroDivisionError:
            print("Number of sides must be greater than zero")
            return
        #exits the program once the screen is clicked on
        self.s.exitonclick()

#calls the class so that it starts the program
if __name__ == '__main__':
    drawer = ShapeDrawingTool()
    drawer.start()