from manim import *

class HelloWorld(Scene):
    def construct(self):
        # Create a text Mobject
        text = Text("Hello World")
        
        # Display the text on the screen using the Write animation
        self.play(Write(text))
        
        # Wait for a moment before the animation finishes
        self.wait()
