# Marketplace Architecture (C4 Model / LikeC4)

## Overview

This repository contains the architectural model of an online marketplace platform designed using the C4 methodology and implemented in LikeC4 DSL.

The architecture is described on three levels:

- Level 1 - System Context
- Level 2 - Container Diagram
- Level 3 - Component Diagram (Order Service)

The goal of this project is to show how a scalable marketplace can be structured using microservices and event-driven communication with clearly separated domains.

---

# C4 Level 1 - System Context

At the highest level, the Marketplace Platform interacts with users and several external systems.

## Actors

- Buyer - browses products and places orders
- Seller - manages products and processes sales
- Admin - moderates listings and resolves issues

## External Systems

- Payment Provider - authorizes and captures payments
- Logistics Provider - creates shipments and tracks delivery
- Notification Provider - sends email, SMS and push messages
- Identity Provider - handles OAuth / OpenID authentication

The marketplace acts as the central coordination system between these actors and services.

---

# C4 Level 2 - Container Architecture

The platform follows a microservice architecture with clear responsibility boundaries.

## User Interface Layer

- Web App (React / Next.js)
- Mobile App (iOS / Android)
- API Gateway - routing, authentication and rate limiting

## Core Services

- Auth Service - authentication and session management
- Catalog Service - products and categories
- Search Service - search and ranking logic
- Cart Service - shopping cart state
- Order Service - order lifecycle management
- Payment Service - payment processing
- Inventory Service - stock tracking
- Shipping Service - shipment management
- Notification Service - message delivery
- Review Service - ratings and feedback
- Admin Service - moderation and administrative tools

## Data Layer

Each service owns its database:

- Users DB
- Catalog DB
- Orders DB
- Inventory DB
- Reviews DB

Shared infrastructure components:

- Redis - caching and session storage
- Message Broker (Kafka / RabbitMQ) - asynchronous communication

No service directly accesses another service's database.

---

# Architectural Style

The system combines several patterns:

- Microservices architecture
- Database per service pattern
- Event-driven communication
- API Gateway pattern
- Externalized authentication

Key characteristics:

- Loose coupling via message broker
- Independent deployment and scaling
- Clear bounded contexts
- No shared databases between domains

---

# C4 Level 3 - Order Service Components

The Order Service is internally structured into several components:

- Order API - processes HTTP checkout requests
- Order Orchestrator - coordinates business workflow
- Order Repository - handles persistence
- Outbox Publisher - ensures reliable event publication

## Order Processing Flow

1. Validate order request
2. Reserve inventory
3. Initiate payment
4. Create shipment
5. Persist order state
6. Publish domain events

The service uses the outbox pattern to guarantee reliable event delivery.

---

# Event-Driven Design

Example domain events:

- OrderCreated
- OrderPaid
- PaymentSucceeded
- StockChanged
- ShipmentStatusChanged

Services react to these events asynchronously, which reduces direct dependencies between them.

---

# Technology Assumptions

The architecture is technology-agnostic, but assumes:

- REST APIs for synchronous calls
- Kafka or RabbitMQ for messaging
- PostgreSQL for relational storage
- Redis for caching
- OAuth / OIDC for authentication

---

# Repository Structure

```
docs/
  architecture.likec4
  c4-container.puml
out/docs/c4-container/
  c4-container.png
```

- architecture.likec4 - full C4 model in LikeC4 DSL
- c4-container.puml - optional PlantUML version
- c4-container.png - rendered container diagram

---

# Running the Project

This repository contains only architectural diagrams created with LikeC4.  
There is no backend implementation included.

## Viewing the Diagrams

1. Install Visual Studio Code
2. Install the "LikeC4" extension
3. Open:

   docs/architecture.likec4

4. Use the preview panel to render the diagrams

## Rendering via CLI (optional)

If LikeC4 CLI is installed:

```bash
likec4 render docs/architecture.likec4
```

---

# Conclusion

This repository presents a complete multi-level C4 model of a scalable marketplace system.  
It demonstrates service separation, event-driven integration and typical production architectural patterns without tying the design to a specific implementation.