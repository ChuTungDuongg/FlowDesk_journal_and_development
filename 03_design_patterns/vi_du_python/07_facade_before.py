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

tv = TV()
speaker = Speaker()
light = Light()
player = MoviePlayer()
# Client phải tự nhớ đúng thứ tự cho mỗi lần xem phim.
print(tv.turn_on())
print(speaker.turn_on())
print(light.turn_off())
print(player.play("Interstellar"))
