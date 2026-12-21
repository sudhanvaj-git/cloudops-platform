FROM jenkins/jenkins:lts-jdk21

USER root

# Install Docker CLI and required utilities
RUN apt-get update && \
    apt-get install -y docker.io wget gnupg python3-venv && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Add official Trivy repository
RUN mkdir -p -m 755 /etc/apt/keyrings && \
    wget -qO- https://aquasecurity.github.io/trivy-repo/deb/public.key | \
    gpg --dearmor -o /etc/apt/keyrings/trivy.gpg && \
    chmod 644 /etc/apt/keyrings/trivy.gpg && \
    echo "deb [signed-by=/etc/apt/keyrings/trivy.gpg] https://aquasecurity.github.io/trivy-repo/deb generic main" \
    > /etc/apt/sources.list.d/trivy.list && \
    apt-get update && \
    apt-get install -y trivy && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

USER jenkins
