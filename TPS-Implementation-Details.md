# TPS Implementation Details

A developer-centric guide for setting up the Transaction Processing System (TPS).
This document walks through prerequisites, configuration, troubleshooting, and
support escalation so developers can get a working TPS environment without relying
on the support team.

---

## Table of Contents

1. [Introduction](#introduction)
2. [Pre-requisites](#pre-requisites)
3. [Step-by-Step Configuration](#step-by-step-configuration)
4. [Troubleshooting](#troubleshooting)
5. [Support Contact](#support-contact)
6. [Maintenance](#maintenance)

---

## Introduction

The **Transaction Processing System (TPS)** is the platform responsible for
receiving, validating, and processing transactional events across NXOP services.
It provides a consistent, auditable pipeline for handling high-volume transactions
with retry semantics, structured logging, and observability built in.

This guide is intended for **developers** who need to configure and run TPS
locally or in a shared development environment. It focuses on the common setup
path and intentionally excludes advanced topics such as backend API integrations
and highly customized deployment scenarios.

**Why this matters:**

- **Faster onboarding** — a single, authoritative setup reference.
- **Reduced support dependence** — self-service configuration and troubleshooting.
- **Improved documentation** — all critical configuration steps in one place.

---

## Pre-requisites

Confirm every item below **before** starting configuration. Setup will fail if any
required dependency, tool, or permission is missing.

### Required Tools

| Tool             | Minimum Version | Purpose                          |
|------------------|-----------------|----------------------------------|
| Java (JDK)       | 21              | Runtime for TPS services         |
| Maven            | 3.9.11          | Build and dependency management   |
| Git              | 2.30+           | Source control                   |
| Docker           | 24+             | Local dependencies (containers)  |

### Required Access & Permissions

- Read/write access to the **TPS repository**.
- Access credentials for the target environment (dev/test) provisioned via your
  team's secrets manager — **never hardcode credentials**.
- Network access to downstream dependencies (message broker, datastore).

### Validation of Pre-requisites

Run the following to confirm your toolchain before proceeding:

```bash
java -version      # Expect 21.x
mvn -version       # Expect 3.9.11 or later
git --version      # Expect 2.30 or later
docker --version   # Expect 24 or later
```

If any command fails or reports a lower version, resolve it before continuing
(see [Troubleshooting](#troubleshooting)).

---

## Step-by-Step Configuration

Follow these steps in order. Each step is self-contained; complete one before
moving to the next.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/mallikarjuna-aa/tps-docs.git
cd tps-docs
```

### Step 2 — Configure Environment Variables

TPS reads its runtime configuration from environment variables. Create a local
`.env` file (never commit it) with the required fields:

```bash
# .env
TPS_ENV=dev
TPS_BROKER_URL=localhost:9092
TPS_DB_URL=mongodb://localhost:27017/tps
TPS_LOG_LEVEL=INFO
```

| Field            | Required | Description                                   |
|------------------|----------|-----------------------------------------------|
| `TPS_ENV`        | Yes      | Target environment (`dev`, `test`).           |
| `TPS_BROKER_URL` | Yes      | Message broker bootstrap address.             |
| `TPS_DB_URL`     | Yes      | Datastore connection string.                  |
| `TPS_LOG_LEVEL`  | No       | Log verbosity (defaults to `INFO`).           |

### Step 3 — Start Local Dependencies

```bash
docker compose up -d
```

This starts the message broker and datastore containers required by TPS. Confirm
they are healthy:

```bash
docker compose ps
```

### Step 4 — Build the Project

```bash
mvn clean install
```

A successful build confirms that all dependencies resolve and the code compiles.

### Step 5 — Run TPS

```bash
mvn spring-boot:run
```

### Step 6 — Verify the Setup

Confirm the service is up via the Actuator health endpoint:

```bash
curl http://localhost:8080/actuator/health
```

Expected response:

```json
{ "status": "UP" }
```

A `status` of `UP` means TPS is configured and running correctly.

---

## Troubleshooting

Common setup issues and their resolutions.

### Incomplete or Missing Dependencies

**Symptom:** Build fails with `command not found` or a version mismatch error.

**Resolution:**

1. Re-run the validation commands in [Pre-requisites](#validation-of-pre-requisites).
2. Install or upgrade any tool reporting an incorrect version.
3. Restart your terminal so `PATH` changes take effect, then retry.

### Unsupported Environment

**Symptom:** TPS fails to start or behaves inconsistently.

**Resolution:**

1. Confirm your OS and architecture are supported (Linux/macOS/Windows on x64 or
   arm64).
2. Verify Java reports version 21 with `java -version`.
3. Ensure Docker is running and has sufficient allocated memory (4 GB+).

### Permission Errors

**Symptom:** `403 Forbidden`, `Access denied`, or repository clone failures.

**Resolution:**

1. Confirm you have read/write access to the TPS repository.
2. Verify your Git credentials or SSH key are configured correctly.
3. Ensure environment credentials are provisioned via your secrets manager and
   exported into your shell — do not commit them.

### Service Fails Health Check

**Symptom:** `/actuator/health` returns `DOWN` or does not respond.

**Resolution:**

1. Check that local dependencies are running: `docker compose ps`.
2. Verify `TPS_BROKER_URL` and `TPS_DB_URL` point to reachable services.
3. Review application logs for the failing component and correct the related
   environment variable.

---

## Support Contact

If an issue remains unresolved after following the [Troubleshooting](#troubleshooting)
section, escalate using the paths below.

| Escalation Level | Channel                        | When to Use                              |
|------------------|--------------------------------|------------------------------------------|
| 1 — Team Chat    | `#tps-support` (Slack/Teams)   | First point of contact for setup issues. |
| 2 — Email        | `tps-support@example.com`      | Non-urgent, detailed questions.          |
| 3 — On-call      | TPS on-call rotation (PagerDuty) | Blocking issues in shared environments.  |

When escalating, include:

- The exact command you ran and its full output.
- Your environment (`TPS_ENV`) and tool versions.
- Any relevant log excerpts (with secrets redacted).

---

## Maintenance

This document is owned and maintained by the **development team**. As TPS evolves:

- Update configuration steps, fields, and version requirements to match the
  current codebase.
- Keep the [Troubleshooting](#troubleshooting) section aligned with newly
  discovered issues and their resolutions.
- Preserve the existing section structure (Introduction, Pre-requisites,
  Step-by-Step Configuration, Troubleshooting, Support Contact) so the document
  stays consistent and predictable for readers.
