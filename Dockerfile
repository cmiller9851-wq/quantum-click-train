FROM python:3.12-slim
WORKDIR /app
COPY src/ /app/src/
ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python", "src/cra_quantum_mesh.py"]
