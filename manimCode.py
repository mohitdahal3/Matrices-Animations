from manim import *
from math import sqrt

class Scene1(Scene):
    def construct(self):
        originalPlane = NumberPlane(
            x_range=(-19 , 19 , 1),
            y_range=(-10.68 , 10.68 , 1),
            x_length=32,
            y_length=18,
        )
        originalPlane.set_stroke(opacity=0.3 , color=WHITE , width=1)

        originalPlaneDense = NumberPlane(
            x_range=(-19 , 19 , 0.5),
            y_range=(-10.68 , 10.68 , 0.5),
            x_length=32,
            y_length=18,
        )
        originalPlaneDense.set_stroke(opacity=0.1 , color=WHITE , width=1)
        

        transformedPlane = NumberPlane(
            x_range=(-19 , 19 , 1),
            y_range=(-10.68 , 10.68 , 1),
            x_length=32,
            y_length=18,
        )

        u1 = [2,-1] #Eigenvalues, well not necessarily, it just makes a line and vector
        u2 = [-1,1]
        a3 = [2,-1]

        o = VGroup(Line(originalPlane.c2p(u1[0] , u1[1]) * 15 , originalPlane.c2p(-u1[0],-u1[1]) * 15 , color=RED) , Arrow(start = ORIGIN , end = originalPlane.c2p(u1[0],u1[1]) , buff=0 , color=YELLOW))
        o2 = VGroup(Line(originalPlane.c2p(u2[0] , u2[1]) * 15 , originalPlane.c2p(-u2[0],-u2[1]) * 15 , color=RED) , Arrow(start = ORIGIN , end = originalPlane.c2p(u2[0],u2[1]) , buff=0 , color=YELLOW))
        a3 = Arrow(start = ORIGIN , end = originalPlane.c2p(a3[0],a3[1]) , buff=0 , color=YELLOW)

        # v = 0.5
        # gamma = 1/sqrt(1 - (v*v))

        # M = [
        #     [gamma , v * gamma],
        #     [v * gamma, gamma]
        # ]

        # M2 = [
        #     [gamma , -v * gamma],
        #     [-v * gamma , gamma]
        # ]

        M3 = [
            [1 , 2],
            [2 , 4]
        ]

        M4 = [
            [1/4 , 1/4],
            [1/4 , 5/4]
        ]

        self.add(originalPlane , originalPlaneDense , transformedPlane)
        self.wait(0.5)

        self.play(Create(o))
        # self.play(Create(o2))
        self.play(Create(a3))


        # self.play(ApplyMatrix(M , transformedPlane) , ApplyMatrix(M , o) , ApplyMatrix(M , o2))
        # self.play(ApplyMatrix(M , transformedPlane))
        # self.play(ApplyMatrix(M2 , transformedPlane))

        self.play(ApplyMatrix(M3 , transformedPlane) , ApplyMatrix(M3 , a3) , ApplyMatrix(M3 , o))
    
        self.wait(0.5)