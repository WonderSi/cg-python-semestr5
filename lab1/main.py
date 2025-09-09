import turtle
import tkinter as tk


class CircleSquareAndTriangle:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("900x600")

        self.canvas = tk.Canvas(self.root, width=600, height=400, bg="white")
        self.canvas.pack(side=tk.LEFT, padx=10, pady=10)

        self.control_panel = tk.Frame(self.root)
        self.control_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

        self.screen = turtle.TurtleScreen(self.canvas)

        self.turtle_pen = turtle.RawTurtle(self.screen)
        self.turtle_pen.speed(5)
        self.turtle_pen.shape("turtle")
        self.turtle_pen.color("black")

        self.shapes = {
            'circle': {'visible': False, 'coords': (-150, 0), 'color': 'red', 'sides': 36},
            'square': {'visible': False, 'coords': (0, 0), 'color': 'blue'},
            'triangle': {'visible': False, 'coords': (150, 0), 'color': 'green'}
        }

        self.setup_controls()

    def setup_controls(self):
        container = tk.Frame(self.control_panel)
        container.pack(expand=True)

        circle_frame = tk.LabelFrame(
            container, text="Круг", fg="red")
        circle_frame.pack(fill=tk.X, pady=5)

        tk.Button(circle_frame, text="Показать круг",
                  command=lambda: self.show_shape('circle')).pack(fill=tk.X, pady=2)
        tk.Button(circle_frame, text="Скрыть круг",
                  command=lambda: self.hide_shape('circle')).pack(fill=tk.X, pady=2)

        square_frame = tk.LabelFrame(
            container, text="Квадрат", fg="blue", font=("Arial", 10, "bold"))
        square_frame.pack(fill=tk.X, pady=5)

        tk.Button(square_frame, text="Показать квадрат",
                  command=lambda: self.show_shape('square')).pack(fill=tk.X, pady=2)
        tk.Button(square_frame, text="Скрыть квадрат",
                  command=lambda: self.hide_shape('square')).pack(fill=tk.X, pady=2)

        triangle_frame = tk.LabelFrame(
            container, text="Треугольник", fg="green", font=("Arial", 10, "bold"))
        triangle_frame.pack(fill=tk.X, pady=5)

        tk.Button(triangle_frame, text="Показать треугольник",
                  command=lambda: self.show_shape('triangle')).pack(fill=tk.X, pady=2)
        tk.Button(triangle_frame, text="Скрыть треугольник",
                  command=lambda: self.hide_shape('triangle')).pack(fill=tk.X, pady=2)

    def draw_circle(self, x, y, color):
        self.turtle_pen.penup()
        self.turtle_pen.goto(x, y - 50)
        self.turtle_pen.pendown()
        self.turtle_pen.color(color)
        
        sides = self.shapes['circle'].get('sides')
        self.turtle_pen.circle(50, steps=sides)

    def draw_square(self, x, y, color):
        self.turtle_pen.penup()
        self.turtle_pen.goto(x - 40, y - 40)
        self.turtle_pen.pendown()
        self.turtle_pen.color(color)
        self.turtle_pen.setheading(0)
        
        for _ in range(4):
            self.turtle_pen.forward(80)
            self.turtle_pen.right(90)

    def draw_triangle(self, x, y, color):
        self.turtle_pen.penup()
        self.turtle_pen.goto(x, y + 40)
        self.turtle_pen.pendown()
        self.turtle_pen.color(color)
        self.turtle_pen.setheading(270)
        
        for _ in range(3):
            self.turtle_pen.forward(80)
            self.turtle_pen.right(120)

    def clear_canvas(self):
        self.turtle_pen.clear()

    def redraw_all(self):
        self.clear_canvas()
        
        for shape_name, shape_data in self.shapes.items():
            if shape_data['visible']:
                x, y = shape_data['coords']
                color = shape_data['color']
                
                if shape_name == 'circle':
                    self.draw_circle(x, y, color)
                elif shape_name == 'square':
                    self.draw_square(x, y, color)
                elif shape_name == 'triangle':
                    self.draw_triangle(x, y, color)
            
    def show_shape(self, shape_name):
        if not self.shapes[shape_name]['visible']:
            self.shapes[shape_name]['visible'] = True
            self.redraw_all()
    
    def hide_shape(self, shape_name):
        if self.shapes[shape_name]['visible']:
            self.shapes[shape_name]['visible'] = False
            self.redraw_all()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = CircleSquareAndTriangle()
    app.run()
