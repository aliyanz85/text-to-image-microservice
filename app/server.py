"""
Text-to-Image gRPC Server
Author: Aliyan Zafar
Description: Asynchronous gRPC server implementing the ImageGenerator service
             for distributed text-to-image inference.
"""

import asyncio
import grpc
from concurrent import futures
import generate_pb2
import generate_pb2_grpc
from app.model import generate_image_from_prompt

class ImageGeneratorServicer(generate_pb2_grpc.ImageGeneratorServicer):
    async def GenerateImage(self, request, context):
        prompt = request.prompt
        if not prompt.strip():
            return generate_pb2.ImageResponse(
                image_url="",
                status="400",
                message="Prompt is empty"
            )
        try:
            path = generate_image_from_prompt(prompt)
            return generate_pb2.ImageResponse(
                image_url=path,
                status="200",
                message="Image generated successfully"
            )
        except Exception as e:
            return generate_pb2.ImageResponse(
                image_url="",
                status="500",
                message=f"Server error: {str(e)}"
            )

def serve():
    server = grpc.aio.server()
    generate_pb2_grpc.add_ImageGeneratorServicer_to_server(ImageGeneratorServicer(), server)
    server.add_insecure_port('[::]:50051')
    asyncio.get_event_loop().run_until_complete(server.start())
    asyncio.get_event_loop().run_until_complete(server.wait_for_termination())

if __name__ == '__main__':
    serve()
