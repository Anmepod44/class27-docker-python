# Class 27 — Docker Assignment
## New Era Solutions Academy

---

### Overview

In this assignment you will complete a partially built Docker setup for a Flask web application backed by a PostgreSQL database. The application code is already written — your job is to write the `Dockerfile` and `docker-compose.yml` declarations that containerize and orchestrate it.

---

### Instructions

**1. Clone the project** (if you don't have it already)

```bash
git clone <repository-url>
cd class27-docker
```

**2. Pull the latest changes** (if you already have the repo)

```bash
git pull
```

**3. Checkout the assignment branch**

```bash
git checkout assignment
```

**4. Complete the Dockerfile**

Open `Dockerfile` and replace every `___________` with the correct value.

You need to define:
- The base image
- The working directory
- How dependencies are installed
- How the source code is copied in
- Which port the app exposes
- The command that starts the app

**5. Complete the docker-compose.yml**

Open `docker-compose.yml` and replace every `___________` with the correct value.

You need to define:
- The web service (build, image name, container name, ports, volumes, network, environment variables, dependency on db)
- The database service (image, container name, environment, volume, network, healthcheck)
- The custom network
- The named volume

**6. Test your implementation**

```bash
docker compose up --build
```

All services must start successfully. You should see:

- `class27-web` running and reachable at http://localhost:5000
- `class27-db` passing its healthcheck
- The game loading in the browser
- The discovery page at http://localhost:5000/discovery showing both services as online

---

### Acceptance Criteria

| Check | Expected Result |
|---|---|
| `docker compose up --build` runs without errors | ✅ |
| http://localhost:5000 loads the Snake game | ✅ |
| http://localhost:5000/discovery shows web = Online | ✅ |
| http://localhost:5000/discovery shows db = Online | ✅ |
| `docker compose ps` shows both containers as running | ✅ |

---

### Tips

- Run `docker compose logs web` and `docker compose logs db` if something isn't starting
- The web service depends on the database being healthy before it starts — if the DB healthcheck fails, the web container won't come up
- Environment variable names in the compose file must match exactly what `app.py` expects
- If you get a port conflict, check if something else is using port 5000: `sudo lsof -i :5000`

---

### Submission

Once all services are running, take a screenshot of:
1. Your terminal showing `docker compose ps` with both containers running
2. The browser showing http://localhost:5000/discovery with both services online

Submit both screenshots along with your completed `Dockerfile` and `docker-compose.yml`.

---

*New Era Solutions Academy — Class 27*
