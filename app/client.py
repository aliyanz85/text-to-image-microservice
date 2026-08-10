"""
Text-to-Image gRPC Client
Author: Aliyan Zafar
Description: Standalone client demonstrating gRPC communication with the
             ImageGenerator service for testing and development purposes.
"""

import grpc
import generate_pb2
import generate_pb2_grpc

def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = generate_pb2_grpc.ImageGeneratorStub(channel)
    response = stub.GenerateImage(generate_pb2.TextPrompt(prompt="A sunset over mountains"))
    print("Status:", response.status)
    print("Message:", response.message)
    print("Image URL:", response.image_url)

if __name__ == '__main__':
    run()
