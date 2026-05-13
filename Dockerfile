# =============================================================
# CLASS 27 — New Era Solutions Academy
# STUDENT EXERCISE: Complete this Dockerfile
# =============================================================
#
# GOAL: Containerize the Flask application so it can run
#       inside Docker without any local Python installation.
#
# REQUIREMENTS:
#   - The app runs on Python 3.12
#   - Use a lightweight/slim base image to keep the image small
#   - All application files must be copied into /app inside the container
#   - Dependencies are listed in requirements.txt
#   - The app listens on port 5000
#   - The container should start the app automatically when run
#
# HINTS:
#   - 6 instructions needed: FROM, WORKDIR, COPY, RUN, EXPOSE, CMD
#   - Copy requirements.txt BEFORE the rest of the source code
#     (think about why — Docker layer caching)
#   - pip install should not cache downloaded packages (--no-cache-dir)
#   - CMD should run: python app.py
# =============================================================


# HINT: Choose a base image — official Python, slim variant, version 3.12
FROM ___________

# HINT: Set the working directory inside the container
WORKDIR ___________

# HINT: Copy requirements.txt first, then install dependencies
COPY ___________ .
RUN ___________

# HINT: Copy the rest of the application source code
COPY ___________

# HINT: Tell Docker which port the app listens on
EXPOSE ___________

# HINT: Define the command to start the application
CMD ___________
