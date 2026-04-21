# DevOps Assessment – Microservice + Queue + Worker

## Architecture

Client → Ingress → API → NATS Queue → Worker → Valkey → Prometheus → Grafana

## Components

- API: FastAPI service
- Worker: Background processor
- Queue: NATS JetStream
- Cache: Valkey (Redis-compatible)
- Monitoring: Prometheus + Grafana

## How to Run

1. Deploy Kubernetes cluster (Kind/K3s)
2. Install Helm
3. Deploy services:
   helm install valkey ./infra/helm/valkey
   helm install nats ./infra/helm/nats
   helm install api ./infra/helm/api
   helm install worker ./infra/helm/worker

## Features

- HPA enabled
- Network policies
- Security context (non-root)
- CI/CD pipeline
- Observability with Prometheus & Grafana
