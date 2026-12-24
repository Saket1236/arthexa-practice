# System Design - TripSutra

## 1. Objective

To understand the architecture of a software application, the communication between different components, data storage and system scalability.

## 2. Application Overview

TripSutra is a travel recommendation and exploration application that helps users discover nearby attractions hotels, restaurants and events.

It also provides personalised travel itineraries and budget estimation based on user preferences.

## 3. Technology Stack

| Component | Technology |
|-----------|------------|
| Frontend | Flutter and Dart |
| Backend | Node.js and Express.js |
| Database | PostgreSQL |
| Database Hosting | Neon |
| Backend Hosting | Render |
| Image Storage | Cloudinary |
| AI Integration | OpenRouter |
| Location Services | GPS |

## 4. System Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Flutter Frontend]
    C[GPS Services] -->|Coordinates| B

    B -->|HTTP Request| D[Node.js Backend]
    D -->|JSON Response| B

    D -->|SQL Queries| E[(PostgreSQL Database)]
    E -->|Stored Records| D

    D -->|AI Request| F[OpenRouter]
    F -->|Generated Itinerary| D

    D -->|Upload Images| G[Cloudinary]
    G -->|Image URLs| D
```

## 5. System Components

### Frontend

The frontend is developed using Flutter and is responsible for user interaction, accepting inputs and displaying results.

### Backend

The backend is developed using Node.js and Express.js.
It processes requests, executes business logic and communicates with the database and external services.

### Database

PostgreSQL stores structured information such as tourist attractions, hotels, restaurants and location coordinates.

### AI Service

OpenRouter provides access to AI models for generating personalised travel itineraries and recommendations.

### Cloudinary

Cloudinary stores and delivers images related to tourist attractions and community submissions.

### GPS Services

GPS services provide the user's current location to identify nearby attractions.

## 6. Data Flow

1. The user opens the application.
2. The frontend collects user inputs and GPS coordinates.
3. The frontend sends an API request to the backend.
4. The backend processes the request.
5. The backend retrieves relevant database records.
6. External AI services are called when required.
7. The backend returns a JSON response.
8. The frontend displays the results.

## 7. Data Storage

| Data | Storage Location |
|------|------------------|
| Tourist attractions | PostgreSQL |
| Hotels and restaurants | PostgreSQL |
| Community submissions | PostgreSQL |
| Destination images | Cloudinary |
| Image URLs | PostgreSQL |
| Location request | Temporary request data |

## 8. System Design Question

### What happens when ten times more people use TripSutra?

When ten times more users access TripSutra, the backend and database may experience increased load, resulting in higher latency and reduced performance.

To improve scalability, multiple backend servers can be deployed behind a load balancer.

A cache can store frequently requested destinations to reduce database queries.

Monitoring and logs can help identify failures and maintain system reliability.

