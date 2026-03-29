#!/usr/bin/env python3
"""Quadtree for 2D spatial partitioning."""
import sys

class QuadTree:
    def __init__(self, x, y, w, h, cap=4, depth=0, max_depth=8):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.cap, self.depth, self.max_depth = cap, depth, max_depth
        self.points = []; self.children = None
    def _contains(self, px, py):
        return self.x <= px < self.x+self.w and self.y <= py < self.y+self.h
    def _subdivide(self):
        hw, hh = self.w/2, self.h/2; d = self.depth+1
        self.children = [
            QuadTree(self.x, self.y, hw, hh, self.cap, d, self.max_depth),
            QuadTree(self.x+hw, self.y, hw, hh, self.cap, d, self.max_depth),
            QuadTree(self.x, self.y+hh, hw, hh, self.cap, d, self.max_depth),
            QuadTree(self.x+hw, self.y+hh, hw, hh, self.cap, d, self.max_depth)]
    def insert(self, px, py, data=None):
        if not self._contains(px, py): return False
        if self.children is None and (len(self.points) < self.cap or self.depth >= self.max_depth):
            self.points.append((px, py, data)); return True
        if self.children is None:
            self._subdivide()
            for p in self.points:
                for c in self.children: 
                    if c.insert(*p): break
            self.points = []
        for c in self.children:
            if c.insert(px, py, data): return True
        return False
    def query_range(self, rx, ry, rw, rh):
        res = []
        if not (self.x < rx+rw and self.x+self.w > rx and self.y < ry+rh and self.y+self.h > ry):
            return res
        for px, py, data in self.points:
            if rx <= px < rx+rw and ry <= py < ry+rh: res.append((px, py, data))
        if self.children:
            for c in self.children: res.extend(c.query_range(rx, ry, rw, rh))
        return res

def main():
    import random; random.seed(42)
    qt = QuadTree(0, 0, 100, 100)
    for i in range(200): qt.insert(random.uniform(0,100), random.uniform(0,100), i)
    results = qt.query_range(25, 25, 25, 25)
    print(f"Inserted 200 points, query [25-50]x[25-50]: {len(results)} points")

if __name__ == "__main__": main()
