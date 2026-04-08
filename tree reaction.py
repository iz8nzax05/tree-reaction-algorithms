import pygame
import sys
import math
import random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

GROWTH_SPEED = 1
BRANCH_ANGLE = math.radians(35)  # More spread
BRANCH_FACTOR = 0.85
MIN_BRANCH_LENGTH = 18  # Minimum length for new branches
MAX_DEPTH = 14
GROW_EVERY_N_FRAMES = 5
MAX_BRANCH_ENDS = 5000

static_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

class Branch:
    def __init__(self, start, angle, length, depth):
        self.start = start
        self.angle = angle
        self.length = 0
        self.target_length = length
        self.depth = depth
        self.finished = False
        self.children = []
        self.static = False

    def grow(self):
        if self.length < self.target_length:
            self.length += GROWTH_SPEED
            if self.length > self.target_length:
                self.length = self.target_length
        else:
            if not self.finished and self.depth < MAX_DEPTH and self.target_length > MIN_BRANCH_LENGTH:
                self.finished = True
                end = self.get_end()
                num_branches = random.choice([2, 3])
                for _ in range(num_branches):
                    if self.depth == 1:
                        delta = 0
                    else:
                        delta = random.uniform(-BRANCH_ANGLE, BRANCH_ANGLE)
                    new_length = self.target_length * random.uniform(0.8, BRANCH_FACTOR)
                    if new_length >= MIN_BRANCH_LENGTH:
                        child = Branch(
                            end,
                            self.angle + delta,
                            new_length,
                            self.depth + 1
                        )
                        self.children.append(child)
            # If finished and all children are static, mark as static and draw to static_surface
            if self.finished and all(child.static for child in self.children):
                self.static = True
                self.draw_static(static_surface)

    def get_end(self):
        dx = self.length * math.cos(self.angle)
        dy = self.length * math.sin(self.angle)
        return (self.start[0] + dx, self.start[1] + dy)

    def draw(self, surface):
        if self.static:
            return
        end = self.get_end()
        color = (0, 255 - min(self.depth * 15, 200), 0)
        pygame.draw.line(surface, color, self.start, end, max(1, 8 - self.depth))
        for child in self.children:
            child.draw(surface)

    def draw_static(self, surface):
        end = self.get_end()
        color = (0, 255 - min(self.depth * 15, 200), 0)
        pygame.draw.line(surface, color, self.start, end, max(1, 8 - self.depth))
        for child in self.children:
            child.draw_static(surface)

    def update(self, grow_this_frame):
        if not self.static:
            if grow_this_frame:
                self.grow()
            for child in self.children:
                child.update(grow_this_frame)

    def count_branch_ends(self):
        if not self.children:
            return 1
        return sum(child.count_branch_ends() for child in self.children)

def main():
    global static_surface  # <-- Fix: declare global so assignment works
    running = True
    growing = False
    paused = False
    branches = []
    frame_count = 0

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if not growing and not branches:
                    # Start tree
                    branches = [Branch((WIDTH // 2, HEIGHT - 50), -math.pi / 2, 100, 1)]
                    growing = True
                    paused = False
                else:
                    # Reset everything to initial state
                    static_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
                    branches = []
                    growing = False
                    paused = False
                    frame_count = 0

        screen.fill((10, 10, 30))
        screen.blit(static_surface, (0, 0))

        grow_this_frame = (frame_count % GROW_EVERY_N_FRAMES == 0)

        if growing and not paused and branches:
            for branch in branches:
                branch.update(grow_this_frame)
                branch.draw(screen)
            # Count branch ends
            total_ends = sum(branch.count_branch_ends() for branch in branches)
            if total_ends >= MAX_BRANCH_ENDS:
                paused = True  # Pause simulation

        elif paused:
            # Draw the finished tree only (static_surface already blitted)
            for branch in branches:
                branch.draw(screen)

        pygame.display.flip()
        clock.tick(60)
        frame_count += 1

if __name__ == "__main__":
    main()