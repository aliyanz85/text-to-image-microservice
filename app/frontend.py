"""
Text-to-Image Gradio Frontend
Author: Aliyan Zafar
Description: Web-based interface for the text-to-image generation service,
             communicating with the backend via gRPC.
"""

import gradio as gr
import grpc
import generate_pb2
import generate_pb2_grpc

def generate(prompt):
    channel = grpc.insecure_channel('localhost:50051')
    stub = generate_pb2_grpc.ImageGeneratorStub(channel)
    response = stub.GenerateImage(generate_pb2.TextPrompt(prompt=prompt))
    return response.image_url if response.status == "200" else response.message

app = gr.Interface(fn=generate, inputs="text", outputs="text")
app.launch()
