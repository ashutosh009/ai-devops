# Ollama for DevOps & SRE

A hands-on guide to running large language models locally and integrating them with DevOps automation, Kubernetes troubleshooting and CI/CD workflows.

## Prerequisites

-   macOS or Linux, or Docker
-   Python 3 for SDK integration
-   curl and optionally jq
-   Sufficient RAM and disk space for the selected model

## 1. Installation

### macOS

Install from [ollama.com/download](https://ollama.com/download), or use Homebrew:

``` bash
brew install ollama
ollama serve
```

Alternatively, run `brew services start ollama` instead of `ollama serve`. Use only one server instance. Native installation is preferable on Apple Silicon for Metal acceleration.

### Linux

Download and review the official installation script before executing it:

``` bash
curl -fsSL https://ollama.com/install.sh -o install-ollama.sh
less install-ollama.sh
sh install-ollama.sh
sudo systemctl status ollama
```

On systemd systems, start the service if necessary:

``` bash
sudo systemctl enable --now ollama
```

Verify installation:

``` bash
ollama --version
curl http://localhost:11434/api/tags
```

## 2. Download and run a model

``` bash
ollama pull llama3.2:3b
ollama run llama3.2:3b
```

Example prompt: `Explain how to troubleshoot CrashLoopBackOff in Kubernetes.`

Type `/bye` to exit the chat.

  Model            Tag                    Approximate download
  ---------------- -------------------- ----------------------
  Llama 3.2        `llama3.2:1b`                        1.3 GB
  Llama 3.2        `llama3.2:3b`                          2 GB
  Mistral          `mistral`                            4.1 GB
  Qwen 2.5 Coder   `qwen2.5-coder:7b`                   4.7 GB
  Llama 3.1        `llama3.1:8b`                        4.9 GB
  DeepSeek R1      `deepseek-r1:8b`                     5.2 GB

Start with a 1B--3B model on an 8 GB machine or Qwen 2.5 Coder 7B on a 16 GB machine. Actual memory requirements depend on quantisation, context length and other running applications. Download sizes are indicative.

## 3. Architecture

``` mermaid
flowchart TD
    A[CLI] --> D[Ollama server :11434]
    B[Python SDK] --> D
    C[REST API client] --> D
    D --> E[Local inference engine]
    E --> F[Downloaded model weights]
```

Local models can perform inference without a cloud API key. Initial model downloads require internet access.

## 4. REST API

List installed models:

``` bash
curl http://localhost:11434/api/tags
```

Generate a response:

``` bash
curl -s http://localhost:11434/api/generate \
  -H 'Content-Type: application/json' \
  -d '{"model":"llama3.2:3b","prompt":"Explain Kubernetes HPA","stream":false}'
```

Pipe the result to `jq -r '.response'` to extract the generated text.

## 5. Python integration

``` bash
python3 -m venv .venv
source .venv/bin/activate
pip install ollama
```

Create `app.py`:

``` python
import ollama

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {"role": "system", "content": "You are a senior DevOps and SRE expert."},
        {"role": "user", "content": "How do I troubleshoot a Pending EKS pod?"},
    ],
)
print(response.message.content)
```

``` bash
python app.py
```

## 6. Docker deployment

Use this as an alternative to native installation; stop any existing server using port 11434 first.

``` bash
docker run -d --name ollama --restart unless-stopped \
  -p 127.0.0.1:11434:11434 \
  -v ollama:/root/.ollama ollama/ollama

docker exec -it ollama ollama run llama3.2:3b
```

### Docker Compose

Alternatively, create `compose.yaml`:

``` yaml
services:
  ollama:
    image: ollama/ollama
    restart: unless-stopped
    ports:
      - "127.0.0.1:11434:11434"
    volumes:
      - ollama-data:/root/.ollama
volumes:
  ollama-data:
```

``` bash
docker compose up -d
docker compose exec ollama ollama pull llama3.2:3b
```

The example uses CPU inference by default. Docker Desktop on macOS generally does not provide Metal acceleration to Ollama containers. Pin tested image versions for reproducible deployments.

## 7. Custom DevOps assistant

``` bash
ollama pull qwen2.5-coder:7b
```

Create `Modelfile`:

``` dockerfile
FROM qwen2.5-coder:7b
PARAMETER temperature 0.2
PARAMETER num_ctx 8192
SYSTEM """
You are a senior DevOps, Cloud Architect and SRE expert.
Focus on AWS, EKS, Kubernetes, Terraform, Docker, Jenkins,
Linux, networking, observability, security and compliance.
Explain probable root causes and supporting evidence.
Prioritise reliability, security and cost optimisation.
Flag destructive commands and recommend human approval.
State uncertainty and do not invent missing infrastructure details.
"""
```

``` bash
ollama create devops-assistant -f Modelfile
ollama run devops-assistant
```

This configures the base model's prompt and inference parameters; it is not fine-tuning. On memory-constrained systems, reduce context length or select a smaller base model.

## 8. Useful commands

  Command                             Purpose
  ----------------------------------- -------------------------
  `ollama serve`                      Start server
  `ollama list`                       List installed models
  `ollama ps`                         List loaded models
  `ollama pull MODEL`                 Download model
  `ollama run MODEL`                  Start chat
  `ollama stop MODEL`                 Unload model
  `ollama show MODEL`                 Inspect model
  `ollama rm MODEL`                   Remove downloaded model
  `ollama create NAME -f Modelfile`   Create customised model

## 9. Proposed project: AI-powered Kubernetes troubleshooter

``` mermaid
flowchart TD
    A[Kubernetes cluster] --> B[Read-only diagnostic collector]
    B --> C[Sanitise logs, events and pod status]
    C --> D[Python application]
    D --> E[Ollama local LLM]
    E --> F[Probable causes and supporting evidence]
    F --> G[Human review]
```

Implementation roadmap:

-   [ ] Collect pod status, events and bounded log excerpts using namespace-scoped read-only RBAC.
-   [ ] Redact credentials, tokens and sensitive data before inference.
-   [ ] Send diagnostic context to the local model.
-   [ ] Return probable causes, evidence, uncertainty and suggested verification steps.
-   [ ] Test against simulated CrashLoopBackOff, Pending and ImagePullBackOff incidents.
-   [ ] Evaluate correctness, latency and resource consumption.

Other project ideas: Jenkins build failure analyser, RAG-based runbook assistant and incident summarisation.

## 10. Security and operational considerations

-   Keep the API bound to localhost unless protected by authentication, TLS and network access controls. Do not expose an unauthenticated Ollama endpoint publicly.
-   Treat logs and retrieved documents as untrusted data; they may contain prompt injection attempts.
-   Never execute model-generated commands automatically. Validate recommendations using deterministic checks and human approval.
-   Apply least-privilege permissions and avoid sending secrets or sensitive production data.
-   Monitor CPU/GPU utilisation, memory, latency and token throughput.
-   Review model licences before commercial use.

## 11. Troubleshooting

  --------------------------------------------------------------------------------------------------------
  Issue                               Suggested check
  ----------------------------------- --------------------------------------------------------------------
  Connection refused                  Confirm the server is running and port 11434 is reachable locally.

  Address already in use              Check for another native or containerised Ollama instance.

  Model not found                     Run `ollama list` and pull the exact model tag.

  Slow inference or out of memory     Use a smaller model or reduce context length; check `ollama ps`.

  Python import error                 Activate the virtual environment and install the SDK.
  --------------------------------------------------------------------------------------------------------

## References

-   [Official documentation](https://docs.ollama.com/)
-   [Model library](https://ollama.com/library)
-   [Ollama GitHub](https://github.com/ollama/ollama)
-   [Python SDK](https://github.com/ollama/ollama-python)

## Status

This repository guide contains example setup commands and a proposed project architecture. The Kubernetes troubleshooting application is not implemented here. Commands have not been executed against a live Ollama installation; verify compatibility with your operating system and installed release.
