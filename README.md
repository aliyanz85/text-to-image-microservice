# Text-to-Image Generation Microservice

### A Production-Grade Distributed System for AI-Powered Image Synthesis

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![gRPC](https://img.shields.io/badge/gRPC-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge&logo=gradio&logoColor=white)
![Protocol Buffers](https://img.shields.io/badge/Protobuf-4285F4?style=for-the-badge&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)
![AI](https://img.shields.io/badge/AI-Generative-blueviolet?style=for-the-badge)

---

## Author

**Aliyan Zafar** -- AI Engineer

---

## Project Significance

This project demonstrates the architectural competence required to deploy machine learning models at scale in production environments. Rather than building a monolithic application, this system implements a distributed microservice architecture that separates concerns across inference, communication, and presentation layers -- the exact pattern used by industry leaders deploying generative AI systems (Stability AI, Midjourney, DALL-E infrastructure).

The significance lies not merely in generating images from text, but in solving the engineering challenges that arise when serving AI models to concurrent users: efficient binary serialization over the network (Protocol Buffers), high-throughput remote procedure calls (gRPC), asynchronous request handling for non-blocking inference, containerized deployment for horizontal scaling, and a clean separation between the model layer and the serving infrastructure.

This is the kind of system design that differentiates an AI Engineer from a data scientist -- the ability to take a trained model and wrap it in infrastructure that is observable, testable, deployable, and scalable.

---

## Architecture

```
                                    +------------------+
                                    |   Gradio Web UI  |
                                    |  (frontend.py)   |
                                    +--------+---------+
                                             |
                                        gRPC Channel
                                             |
+------------------+                +--------+---------+
|   CLI Client     | ---gRPC--->   |   gRPC Server    |
|   (client.py)    |                |   (server.py)    |
+------------------+                +--------+---------+
                                             |
                                    +--------+---------+
                                    |  Inference Layer  |
                                    |    (model.py)     |
                                    +------------------+
```

### Design Decisions

- **gRPC over REST**: Binary serialization via Protocol Buffers delivers significantly lower latency and smaller payload sizes compared to JSON/REST -- critical when transferring image data at scale.
- **Asynchronous Server**: The async implementation enables the server to handle multiple concurrent generation requests without blocking, a necessity for GPU-bound inference workloads.
- **Service Contract via Protobuf**: The `.proto` file serves as a language-agnostic API contract, enabling polyglot client implementations and automated code generation.
- **Containerized Deployment**: Docker encapsulation ensures reproducible builds and seamless orchestration via Kubernetes or Docker Swarm.

---

## Technical Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| Communication | gRPC + Protocol Buffers | High-performance RPC with strict typing |
| Server | Python asyncio + grpc.aio | Non-blocking concurrent request handling |
| Frontend | Gradio | Rapid prototyping of ML interfaces |
| Containerization | Docker | Reproducible deployment and scaling |
| Testing | pytest | Industry-standard Python test framework |
| Service Definition | proto3 | Forward-compatible schema evolution |

---

## Project Structure

```
text-to-image-microservice/
├── app/
│   ├── server.py          # Async gRPC server with input validation
│   ├── model.py           # Inference engine (model integration layer)
│   ├── frontend.py        # Gradio web interface (gRPC client)
│   └── client.py          # Standalone gRPC client for testing
├── proto/
│   └── generate.proto     # Service contract definition
├── test_app.py            # Unit test suite
├── Dockerfile             # Container build specification
├── requirements.txt       # Dependency manifest
└── README.md              # Project documentation
```

---

## Getting Started

### Prerequisites

- Python 3.9+
- Docker (for containerized deployment)

### Installation

```bash
git clone https://github.com/aliyanzafar/text-to-image-microservice.git
cd text-to-image-microservice
pip install -r requirements.txt
```

### Generate gRPC Stubs

```bash
python -m grpc_tools.protoc -I=proto --python_out=. --grpc_python_out=. proto/generate.proto
```

### Run the Server

```bash
python app/server.py
```

### Launch the Web Interface

```bash
python app/frontend.py
```

Access the interface at `http://localhost:7860`

### Run Tests

```bash
pytest test_app.py -v
```

### Docker Deployment

```bash
docker build -t text2image-service .
docker run -p 50051:50051 text2image-service
```

---

## Key Engineering Principles Demonstrated

1. **Separation of Concerns** -- Each component has a single responsibility and communicates through well-defined interfaces.
2. **Contract-First Design** -- The protobuf definition serves as the authoritative API specification before any implementation begins.
3. **Defensive Programming** -- Input validation and structured error responses prevent cascading failures.
4. **Infrastructure as Code** -- The Dockerfile codifies the entire deployment environment.
5. **Testability** -- The modular architecture enables isolated unit testing of each component.

---

## Future Roadmap

- Integration of Stable Diffusion / DALL-E model weights for actual inference
- Authentication layer with JWT-based access control
- Redis caching for repeated prompts
- Prometheus metrics and Grafana observability dashboard
- Kubernetes Helm charts for orchestrated deployment
- Load balancing with connection pooling for multi-GPU inference

---

## License

MIT License

Copyright (c) 2024 Aliyan Zafar

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
