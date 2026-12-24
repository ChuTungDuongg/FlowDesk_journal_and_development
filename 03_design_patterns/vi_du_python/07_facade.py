import unittest
from abc import ABC, abstractmethod

class TV:
    def turn_on(self):
        return "TV on"

class Speaker:
    def turn_on(self):
        return "Speaker on"

class Light:
    def turn_off(self):
        return "Light off"

class MoviePlayer:
    def play(self, movie):
        return f"Play {movie}"

class HomeTheaterFacade:
    def __init__(self):
        self.tv = TV()
        self.speaker = Speaker()
        self.light = Light()
        self.player = MoviePlayer()

    def watch_movie(self, movie):
        return [self.tv.turn_on(), self.speaker.turn_on(),
                self.light.turn_off(), self.player.play(movie)]


class TestExample(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(HomeTheaterFacade().watch_movie("Interstellar"),
                         ["TV on", "Speaker on", "Light off", "Play Interstellar"])

def demo():
    theater = HomeTheaterFacade()
    for step in theater.watch_movie("Interstellar"):
        print(step)

if __name__ == "__main__":
    demo()
