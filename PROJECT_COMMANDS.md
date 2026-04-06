# Document Insights API - Terminal Commands

This file lists all commands to **run, monitor, and stop** the project in proper sequence.

---

## 1. Build & Run Project

### Step 1: Navigate to project directory
```bash
cd /path/to/TestProject

Step 2: Build Docker images
docker-compose build
Step 3: Start all services
docker-compose up -d
-d runs containers in detached mode.
Step 4: Check logs (optional)
docker-compose logs -f
2. Check Container Health
Step 5: List containers and status
docker ps
Step 6: Check health of each container
docker inspect --format='{{.Name}}: {{.State.Health.Status}}' $(docker ps -q)
3. Interact with API
Step 7: Test API root endpoint
curl http://localhost:8000/
Step 8: Test API health endpoint
curl http://localhost:8000/health
4. Stop & Remove Project
Step 9: Stop containers
docker-compose down
Step 10: Remove volumes (optional, clears MongoDB data)
docker-compose down -v
5. Other Useful Commands
Restart a single container:
docker restart document_insights_api
View logs of a single container:
docker logs -f document_insights_api
Enter container shell (for debugging):
docker exec -it document_insights_api /bin/bash
Remove all stopped containers and unused images (cleanup):
docker system prune -a