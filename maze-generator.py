import random
import arcade
import tkinter 

# Screen setup
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 600
SPRITE_SCALING = 0.5
SPRITE_SIZE = 64
MOVEMENT_SPEED = 6

# Maze parameters
TILE_EMPTY = 0
TILE_WALL = 1
MAZE_WIDTH = 17  # Set to odd number for proper maze generation
MAZE_HEIGHT = 9

class MazeGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE)
        self.player_list = None
        self.wall_list = None
        self.player_sprite = None
        self.physics_engine = None
        self.start_x = 0
        self.start_y = 0
        self.end_x = 0
        self.end_y = 0

    def setup(self):
        # sprite lists 
        self.player_list = arcade.SpriteList()
        self.wall_list = arcade.SpriteList()

        # generate
        maze = self.create_maze(MAZE_WIDTH, MAZE_HEIGHT)

        x_offset = (SCREEN_WIDTH - MAZE_WIDTH * SPRITE_SIZE) // 2
        y_offset = (SCREEN_HEIGHT - MAZE_HEIGHT * SPRITE_SIZE) // 2

        # wall + path
        for row in range(MAZE_HEIGHT):
            for column in range(MAZE_WIDTH):
                x = x_offset + column * SPRITE_SIZE
                y = y_offset + row * SPRITE_SIZE

                if maze[row][column] == TILE_WALL:
                    wall = arcade.Sprite(":resources:images/tiles/boxCrate_double.png", SPRITE_SCALING)
                    wall.center_x = x
                    wall.center_y = y
                    self.wall_list.append(wall)

        # player sprite at start
        self.start_x = x_offset + SPRITE_SIZE
        self.start_y = y_offset + SPRITE_SIZE
        self.player_sprite = arcade.Sprite(":resources:images/animated_characters/female_person/femalePerson_idle.png", SPRITE_SCALING)
        self.player_sprite.center_x = self.start_x
        self.player_sprite.center_y = self.start_y
        self.player_list.append(self.player_sprite)

        # maze endpoint, red dot or sm
        self.end_x = x_offset + (MAZE_WIDTH - 2) * SPRITE_SIZE
        self.end_y = y_offset + (MAZE_HEIGHT - 2) * SPRITE_SIZE
        maze[MAZE_HEIGHT - 2][MAZE_WIDTH - 2] = TILE_EMPTY  # Ensure end is clear

        # player movement
        self.physics_engine = arcade.PhysicsEngineSimple(self.player_sprite, self.wall_list)

    def create_maze(self, width, height):
        """ Generate a maze using depth-first search """
        maze = [[TILE_WALL for _ in range(width)] for _ in range(height)]

        def carve_passages(x, y):
            maze[y][x] = TILE_EMPTY
            directions = [(0, 2), (2, 0), (0, -2), (-2, 0)]
            random.shuffle(directions)
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 < nx < width - 1 and 0 < ny < height - 1 and maze[ny][nx] == TILE_WALL:
                    maze[y + dy // 2][x + dx // 2] = TILE_EMPTY
                    carve_passages(nx, ny)

        # start carving from the top-left corner (1, 1)
        carve_passages(1, 1)
        return maze

    def on_draw(self):
        """ Render the screen. """
        self.clear()
        self.wall_list.draw()
        self.player_list.draw()

        # start + end markers (red dot)
        arcade.draw_circle_filled(self.start_x, self.start_y, 10, arcade.color.GREEN)
        arcade.draw_circle_filled(self.end_x, self.end_y, 10, arcade.color.RED)

    def on_key_press(self, key, modifiers):
        """ Handle player movement with arrow keys """
        if key == arcade.key.UP:
            self.player_sprite.change_y = MOVEMENT_SPEED
        elif key == arcade.key.DOWN:
            self.player_sprite.change_y = -MOVEMENT_SPEED
        elif key == arcade.key.LEFT:
            self.player_sprite.change_x = -MOVEMENT_SPEED
        elif key == arcade.key.RIGHT:
            self.player_sprite.change_x = MOVEMENT_SPEED

    def on_key_release(self, key, modifiers):
        """ Stop player movement when keys are released """
        if key in (arcade.key.UP, arcade.key.DOWN):
            self.player_sprite.change_y = 0
        elif key in (arcade.key.LEFT, arcade.key.RIGHT):
            self.player_sprite.change_x = 0

    def on_update(self, delta_time):
        """ Update the game state, check for collisions """
        self.physics_engine.update()

def main():
    """ Main function to start the game """
    window = MazeGame(SCREEN_WIDTH, SCREEN_HEIGHT, "Maze Game with Centered Start and End Points")
    window.setup()
    arcade.run()

if __name__ == "__main__":
    main()