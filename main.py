from math import isqrt

import numpy as np
from manim import *


config.background_color = BLACK
config.frame_width = 9
config.frame_height = 16
config.pixel_width = 1080
config.pixel_height = 1920


def is_prime(number: int) -> bool:
    if number < 2:
        return False

    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return False

    return True


class PrimePlot(MovingCameraScene):
    def construct(self):
        max_prime = 30000
        max_radius = 2 * max_prime
        axis_range = [-max_radius, max_radius, max_prime]
        axis_length = 24
        plane_range = [-5 * max_prime, 5 * max_prime, max_prime]
        plane_length = axis_length * (5 * max_prime / max_radius)

        axes = Axes(
            x_range=axis_range,
            y_range=axis_range,
            x_length=axis_length,
            y_length=axis_length,
            axis_config={
                "stroke_color": ManimColor("#85888C"),
                "stroke_width": 2,
                "stroke_opacity": 0.4,
                "include_tip": False,
                "tip_shape": StealthTip,
                "include_ticks": False,
                "include_numbers": False,
            },
        )
        plane = NumberPlane(
            x_range=plane_range,
            y_range=plane_range,
            x_length=plane_length,
            y_length=plane_length,
            faded_line_ratio=4,
            background_line_style={
                "stroke_width": 2,
                "stroke_color": BLUE_D,
                "stroke_opacity": 0.6,
            },
        ).set_color(ManimColor("#83B5F2"))
        self.add(plane)
        colors = [
            "#FF1744",
            "#FF9100",
            "#FFEA00",
            "#76FF03",
            "#00E5FF",
            "#2979FF",
            "#D500F9",
            "#FF1744",
        ]
        def point_for_prime(prime: int):
            radius = max_radius * np.sqrt(prime / max_prime)
            return axes.c2p(radius * np.cos(prime), radius * np.sin(prime))

        prime_points = [
            (prime, point_for_prime(prime))
            for prime in range(2, max_prime + 1)
            if is_prime(prime)
        ]
        color_cycle = color_gradient(colors, 256)
        point_colors = [
            color_cycle[index % len(color_cycle)]
            for index in range(len(prime_points))
        ]
        prime_dots = VGroup(
            *[
                Dot(point, radius=0.035, color=color)
                for (_, point), color in zip(prime_points, point_colors)
            ]
        )
        label_offsets = [UP*0.5]
        prime_labels = VGroup(
            *[
                Text(str(prime), font_size=4, color=point_colors[index]).move_to(
                    point + 0.15 * label_offsets[index % len(label_offsets)]
                )
                for index, (prime, point) in enumerate(prime_points)
            ]
        )
        prime_with_label = VGroup(prime_labels,prime_dots)
        self.add(axes,prime_with_label)
        self.camera.frame.move_to(ORIGIN).set(width=1)
        self.wait(1)
        self.play(
            self.camera.frame.animate.set(width=25.5),
        run_time=15,
            rate_func=rush_into,
        )
        self.wait(1)
        self.play(FadeOut(*self.mobjects))
class Prime_Plot_Title(Scene):
    def construct(self):
        topic = Tex(r"$\mathbb{T}$he $\mathbb{P}$rime $\mathbb{S}$piral").to_edge(UP).scale(1.5)

        coordinate_x_y = Tex(r"$x = r\cos(p),~$",r"$y = \sin(p),~$",r"$r=\sqrt{\dfrac{p}{30000}}$",).next_to(topic,DOWN).shift(DOWN*0.5).scale(0.85)

        rectangle  = SurroundingRectangle(coordinate_x_y,color=BLUE,buff=0.3,corner_radius=0.4)
        G1 = VGroup(topic,coordinate_x_y,rectangle).set_color_by_gradient(BLUE,YELLOW,PURPLE)
        question = Text(r"Do primes carry some pattern?",font="Montserrat",
            weight=BOLD).to_edge(DOWN).shift(UP).set_color_by_gradient(BLUE,YELLOW,PURPLE).scale(0.75)
        self.add(question)
        self.add(G1)
