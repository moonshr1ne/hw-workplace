# Marketplace Architecture (C4 Model / LikeC4)

## Overview

This repository contains the architectural design of an online marketplace platform modeled using the C4 methodology and implemented in LikeC4 DSL.

The architecture is structured across three levels:

- Level 1 — System Context  
- Level 2 — Container Diagram  
- Level 3 — Component Diagram (Order Service)  

The objective is to demonstrate a scalable, event-driven marketplace architecture with clear service boundaries and external integrations.

---

# C4 Level 1 — System Context

At the highest level, the Marketplace Platform interacts with the following actors and external systems.

## Actors

- Buyer — browses products and places orders  
- Seller — manages products and fulfills orders  
- Admin — moderates content and resolves disputes  

## External Systems

- Payment Provider — payment authorization and capture  
- Logistics Provider — shipment creation and tracking  
- Notification Provider — email/SMS/push delivery  
- Identity Provider — OAuth/OpenID authentication  

The marketplace acts as the central system coordinating all interactions.

---

# C4 Level 2 — Container Architecture

The platform follows a microservice architecture with clear separation of responsibilities.

## User Interface Layer

- Web App (React / Next.js)  
- Mobile App (iOS / Android)  
- API Gateway — routing, authentication, rate limiting  

## Core Services

- Auth Service — identity management and session handling  
- Catalog Service — products and categories  
- Search Service — full-text search and ranking  
- Cart Service — shopping cart state  
- Order Service — order lifecycle orchestration  
- Payment Service — payment processing  
- Inventory Service — stock management  
- Shipping Service — shipment handling  
- Notification Service — message dispatch  
- Review Service — ratings and reviews  
- Admin Service — moderation and backoffice operations  

## Data Layer

Each domain service has its own database:

- Users DB  
- Catalog DB  
- Orders DB  
- Inventory DB  
- Reviews DB  

Shared infrastructure:

- Redis — caching and session storage  
- Message Broker (Kafka / RabbitMQ) — asynchronous event communication  

---

# Architectural Style

The system combines several architectural patterns:

- Microservices architecture  
- Database per service pattern  
- Event-driven communication  
- API Gateway pattern  
- Externalized authentication  

Key characteristics:

- Loose coupling through message broker  
- Independent scalability per service  
- Clear bounded contexts  
- No shared databases across domains  

---

# C4 Level 3 — Order Service Components

The Order Service is decomposed into internal components:

- Order API — handles HTTP checkout requests  
- Order Orchestrator — coordinates business workflow  
- Order Repository — persistence layer  
- Outbox Publisher — reliable event publishing  

## Order Processing Flow

1. Validate order request  
2. Reserve inventory  
3. Initiate payment  
4. Create shipment  
5. Persist order state  
6. Publish domain events  

This design ensures transactional consistency and reliable integration with other services.

---

# Event-Driven Design

Domain events include:

- OrderCreated  
- OrderPaid  
- PaymentSucceeded  
- StockChanged  
- ShipmentStatusChanged  

Events allow services to react asynchronously without tight coupling.

---

# Technology Assumptions

The architecture is technology-agnostic but assumes:

- REST APIs for synchronous communication  
- Kafka or RabbitMQ for asynchronous messaging  
- PostgreSQL for relational persistence  
- Redis for caching  
- OAuth / OIDC for authentication  

---

# Repository Structure


docs/
architecture.likec4 # Full C4 model
c4-container.puml # Optional PlantUML version
out/docs/c4-container/
c4-container.png # Rendered diagram
# Conclusion

This repository provides a complete multi-level C4 architectural model of a scalable marketplace platform.  
It demonstrates clean service separation, event-driven integration, and production-ready architectural patterns.

# Running the Project

This repository contains an architectural model built with LikeC4.  
There is no executable backend application included — only architectural diagrams.

## How to View the Diagrams

1. Install Visual Studio Code
2. Install the "LikeC4" extension
3. Open the file:

   docs/architecture.likec4

4. Use the preview panel to render diagrams.

## Rendering Output (Optional)

If using CLI (if installed):

```bash
likec4 render docs/architecture.likec4
