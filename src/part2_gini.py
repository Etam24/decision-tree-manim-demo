from manim import *
import random

class GiniIntuition(Scene):
    def construct(self):
        title = Text("¿Qué hace a un 'Split' bueno?", font_size=40).to_edge(UP)
        self.play(Write(title))
        
        dots = VGroup()
        colors = [RED, BLUE]
        for _ in range(20):
            color = random.choice(colors)
            dot = Dot(color=color, point=[random.uniform(-2, 2), random.uniform(-2, 2), 0])
            dots.add(dot)
            
        self.play(Create(dots))
        self.wait(1)

        label_impurity = Text("Impureza (Gini)", font_size=24).to_edge(LEFT).shift(UP*1)
        bar_bg = Rectangle(width=0.5, height=3, color=WHITE).next_to(label_impurity, DOWN)
        bar_fill = Rectangle(width=0.5, height=2.8, color=RED, fill_opacity=1).move_to(bar_bg.get_bottom(), aligned_edge=DOWN)
        
        self.play(Write(label_impurity), Create(bar_bg), FadeIn(bar_fill))
        self.wait(2)
        
        # Aquí puedes seguir añadiendo el resto de la animación...
        self.wait(2)
