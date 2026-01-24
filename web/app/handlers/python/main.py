# app/handlers/python/main.py
import socket
import json
import base64
import torch
import numpy as np
import cv2
import os
from os.path import join, dirname
import sys

sys.path.append(os.path.abspath(join(dirname(__file__), "../../../../model")))

from ai.pipeline import PipeLine
from ai.mathagent import MathAgent

HOST = "127.0.0.1"
PORT = 50505

with open(os.path.abspath(join(dirname(__file__), "../../../../model/ml/classes.json")), "r") as f:
    label_to_index = json.load(f)

pipe = PipeLine(label_to_index)
math = MathAgent()

def read_image_from_base64(encoded_str):
    image_bytes = base64.b64decode(encoded_str)
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    return img

def predict(image):
    exp = pipe.lookAtImage(image)
    result = math.evaluate_expr(exp)
    return {"expression":exp, "prediction": result}

def handle_client(conn):
    buffer = b""
    while True:
        data = conn.recv(4096)
        if not data:
            print('No data!')
            break

        buffer += data
        while b"\n" in buffer:
            line, buffer = buffer.split(b"\n", 1)
            try:
                req = json.loads(line.decode())
                img = read_image_from_base64(req["image"])
                resp = predict(img)
            except Exception as e:
                print(e)
                resp = {"error": str(e)}

            conn.sendall((json.dumps(resp) + "\n").encode())

    conn.close()

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print("Python ML server listening on", PORT)

        while True:
            conn, _ = s.accept()
            handle_client(conn)

if __name__ == "__main__":
    print ("=== PYTHON SERVER STARTED ===")
    main()
    print ("=== PYTHON SERVER STOPED ===")
