import tkinter as tk
from PIL import ImageGrab
import numpy as np
import json

from ml.cnn.model import loadTrainedModel
from ai.pipeline import PipeLine
from ai.mathagent import MathAgent

with open(__file__+"/../ml/classes.json", "r") as f:
    label_to_index = json.load(f)

print(len(label_to_index))


model = loadTrainedModel()
pipeline = PipeLine(label_to_index, model=model)

mathAgent = MathAgent()

root = tk.Tk()
root.title("MathVision AI")

canvas = tk.Canvas(root, width=1000, height=280, bg='black',
    highlightthickness=0,
    bd=0)
canvas.pack()

last_x, last_y = None, None

def xy(event):
    global last_x, last_y
    last_x, last_y = event.x, event.y

def addLine(event):
    global last_x, last_y
    x, y = event.x, event.y
    canvas.create_line(last_x, last_y, x, y, width=8, fill='white', capstyle='round', smooth=False)
    last_x, last_y = x, y

def predict(_):
    result_label.config(text="Expression: None")
    x = root.winfo_rootx() + canvas.winfo_x()
    y = root.winfo_rooty() + canvas.winfo_y()
    x1 = x + canvas.winfo_width()
    y1 = y + canvas.winfo_height()
    img = ImageGrab.grab().crop((x, y, x1, y1)).convert('L')
    img = np.array(img)
    
    exp = pipeline.lookAtImage(img)
    
    result_label.config(text=f"Expression: {exp}={mathAgent.evaluate_expr(exp)}")
    
canvas.bind('<Button-1>', xy)
canvas.bind('<B1-Motion>', addLine)
canvas.bind('<ButtonRelease-1>', predict)

result_label = tk.Label(root, text="Expression: None", font=("Helvetica", 16))
result_label.pack()

def clear():
    canvas.delete("all")
    result_label.config(text="Expression: None")
    
clear_btn = tk.Button(root, text="Clear", command=clear)
clear_btn.pack()

root.mainloop()
