import tkinter as tk

class DrawingPad:
    def __init__(self, root):
        self.root = root
        self.root.title("Drawing Pad")
        self.canvas = tk.Canvas(self.root, bg="white", width=600, height=400)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw)        
        self.canvas.bind("<ButtonRelease-1>", self.stop_draw) 
        self.last_x, self.last_y = None, None
        self.drawing = False
    def start_draw(self, event):
        self.drawing = True
        self.last_x, self.last_y = event.x, event.y
    def draw(self, event):
        if self.drawing:
            self.canvas.create_line(self.last_x, self.last_y, event.x, event.y, fill="black", width=2)
            self.last_x, self.last_y = event.x, event.y
    def stop_draw(self, event):
        self.drawing = False
        self.last_x, self.last_y = None, None
if __name__ == "__main__":
    root = tk.Tk()
    pad = DrawingPad(root)
    root.mainloop()