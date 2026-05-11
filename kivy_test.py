#& C:/Users/denny/AppData/Local/Programs/Python/Python312/python.exe c:/Users/denny/vscode/test/kivy_test.py

from kivy.app import App
from kivy.uix.widget import Widget

from kivy.vector import Vector 
from kivy.graphics import Ellipse
from kivy.clock import Clock
import os
os.environ['KIVY_GL_BACKED'] = 'angle_sdl2'

class Ball(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.speed = (0,0)
        self.size = (50,50)
        with self.canvas:
            self.ellipse = Ellipse(pos=self.pos,sixe=self.size)
    
    def move(self):
        self.pos = Vector(*self.speed) + self.pos
    
    def on_pos(self,instance,value):
        self.ellipse.pos = self.pos

class Playground(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ball = Ball()
        self.add_widget(self.ball)
        self.refrash_rate = 1//60
        self.x_speed = 1
        self.y_speed = 0

    def on_size(self,instance,value):
        self.ball.center = self.center

    def update(self,dt):
        x = self.ball.pos[0]
        y = self.ball.pos[1]
        width = self.width
        height = self.height
        x_speed = self.x_speed
        y_speed = self.y_speed
        if height*0.75 < y:
            y_speed = -1
        if height*0.25 > y:
            y_speed = 1
        
        x += x_speed
        y += y_speed
        self.ball.pos[0] = x
        self.ball.pos[1] = y
        self.x_speed = x_speed
        self.y_speed = y_speed
        self.ball.move()

class BallApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.playground = Playground()

        def build(self):
            if not hasattr(self,'refrash_rate'):
                self.playground.refrash_rate = 1.0/60.0
            Clock.schedule_interval(self.playground.update,self.refrash_rate)
            return self.playground
        
if __name__ == '__main__':
    refrash_rate = 1.0/60.0
    x_speed = 0
    y_speed = 1

    ballapp = BallApp()
    ballapp.refrash_rate = refrash_rate
    ballapp.playground.x_speed = x_speed
    ballapp.playground.y_speed = y_speed
    ballapp.run()