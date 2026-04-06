# Document Insights API - Use Case & Architecture

## 1. Project Use Case

**Document Insights API** is designed to manage, store, and analyze user documents efficiently. The main functionalities include:

- Upload documents and extract content.
- Prevent duplicate documents using content hash.
- Store documents in MongoDB and use Redis for caching frequently accessed data.
- Provide API endpoints for document operations (CRUD) and system health.
- Support scalable deployment using Docker.

**Target Users:**  
- Businesses managing large amounts of documents.
- Developers needing an API to integrate document storage and search functionality.
- Analysts requiring quick access to document insights.

---

## 2. Architecture Diagram

    +-----------------------+
    |     FastAPI API       |
    |   (Document Insights) |
    +-----------------------+
             |
             v
    +-----------------------+
    |       Redis Cache     |
    +-----------------------+
             |
             v
    +-----------------------+
    |       MongoDB         |
    | (Documents Database)  |
    +-----------------------+


**Description:**  
- **API Layer (FastAPI)** handles HTTP requests, routing, and business logic.  
- **Cache Layer (Redis)** provides fast access to frequently accessed data.  
- **Database Layer (MongoDB)** stores all documents, indexes, and metadata for persistence.  

---

## 3. Layers & File Mapping

| Layer               | Purpose                                      | Files / Folders                       |
|--------------------|----------------------------------------------|--------------------------------------|
| **API / Routes**    | Handle HTTP requests, validation & response | `app/api/routes/documents.py` <br> `app/api/routes/health.py` |
| **Database Layer**  | Database connection and index creation      | `app/db/mongo.py` <br> `app/db/indexes.py` |
| **Cache Layer**     | Redis initialization and cache operations  | `app/db/redis.py`                    |
| **Main App Layer**  | App startup/shutdown events, router inclusion | `app/main.py`                        |
| **Models / Schemas**| Define document structures and validations | `app/models/*.py`                    |
| **Utils / Helpers** | Shared helper functions                     | `app/utils/*.py`                      |

---

## 4. Notes

- **Dockerized Deployment**: Each layer (API, Redis, MongoDB) runs in separate containers for isolation and scalability.  
- **Health Checks**: Docker monitors container health via `/health` endpoint (API), `PING` (Redis), and `db.adminCommand('ping')` (MongoDB).  
- **Logging**: Containers log into rotating files to prevent disk space overflow.

