<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="560" alt="Dmytro Siniukov, Senior Software Engineer">
</picture>

**Software architecture · Backend & distributed systems · Cloud · Applied AI**

[![GitHub](assets/contact/github.svg)](https://github.com/dsiniukov)
[![LinkedIn](assets/contact/linkedin.svg)](https://www.linkedin.com/in/dsiniukov/)
[![siniukov.com](assets/contact/website.svg)](https://siniukov.com)
[![Email: dmytro@siniukov.com](assets/contact/email.svg)](mailto:dmytro@siniukov.com)

## About

I design and build backend and full-stack systems: APIs, data-heavy services and the cloud infrastructure underneath them. What I care about most is architecture, and in particular keeping systems correct when work runs concurrently, messages arrive twice or a dependency fails halfway through.

I co-founded a startup and led its backend team, and I founded and built my own product, Karaoke UA, end to end. My master's studies at KTH Royal Institute of Technology led me into research in deep learning and recommender systems. That research is ongoing, and it shapes my applied AI work in NLP, LLM-based features and data pipelines. My full work history is on [LinkedIn](https://www.linkedin.com/in/dsiniukov/).

## Engineering expertise

- **Backend & APIs.** Service and API design in Python, relational modelling and SQL, asynchronous processing, idempotent writes and safe schema migrations.
- **Architecture & distributed systems.** Modular monoliths and services, message-driven workflows, delivery semantics, concurrency control and documented trade-offs.
- **Full-stack product development.** React and TypeScript frontends, account and sign-in flows, and taking a product from first commit to a live public service.
- **Cloud & infrastructure.** Serverless AWS (Lambda, DynamoDB, S3, CloudFront), infrastructure as code with the Serverless Framework, AWS CDK and Terraform, containers with Docker and Kubernetes, Cloudflare at the edge.
- **Data engineering.** Data modelling across relational and NoSQL stores, and batch and stream processing. My hands-on Spark and Kafka work comes from graduate coursework at KTH.
- **AI & machine learning.** Deep learning with PyTorch and TensorFlow, NLP with transformer models, recommender systems, LLM integration and retrieval-augmented generation.
- **Software quality.** Tests aimed at real failure modes, CI that runs from linting to end-to-end browser tests, and reproducible container-based environments.

## Technology

**Languages**\
![Python](assets/stack/python.svg)
![TypeScript](assets/stack/typescript.svg)
![SQL](assets/stack/sql.svg)

**Backend**\
![FastAPI](assets/stack/fastapi.svg)
![Django](assets/stack/django.svg)
![Flask](assets/stack/flask.svg)
![aiohttp](assets/stack/aiohttp.svg)
![SQLAlchemy](assets/stack/sqlalchemy.svg)
![Celery](assets/stack/celery.svg)

**Frontend**\
![React](assets/stack/react.svg)
![Vite](assets/stack/vite.svg)
![Tailwind CSS](assets/stack/tailwind-css.svg)

**Data & messaging**\
![PostgreSQL](assets/stack/postgresql.svg)
![Redis](assets/stack/redis.svg)
![DynamoDB](assets/stack/dynamodb.svg)
![RabbitMQ](assets/stack/rabbitmq.svg)
![Apache Kafka](assets/stack/kafka.svg)

**Cloud & infrastructure**\
![AWS](assets/stack/aws.svg)
![AWS Lambda](assets/stack/aws-lambda.svg)
![Serverless Framework](assets/stack/serverless.svg)
![Terraform](assets/stack/terraform.svg)
![Docker](assets/stack/docker.svg)
![Kubernetes](assets/stack/kubernetes.svg)
![Nginx](assets/stack/nginx.svg)
![Cloudflare](assets/stack/cloudflare.svg)

**Data & AI**\
![PyTorch](assets/stack/pytorch.svg)
![TensorFlow](assets/stack/tensorflow.svg)
![Hugging Face Transformers](assets/stack/hugging-face.svg)
![NumPy](assets/stack/numpy.svg)
![Apache Spark](assets/stack/spark.svg)
![LLMs](assets/stack/llms.svg)
![RAG](assets/stack/rag.svg)
![NLP](assets/stack/nlp.svg)

**Testing & delivery**\
![Pytest](assets/stack/pytest.svg)
![Cypress](assets/stack/cypress.svg)
![GitHub Actions](assets/stack/github-actions.svg)

## Selected work

### [Karaoke UA](https://karaoke-ua.com/en)

*Live product · founder · source code is private*

A bilingual (Ukrainian and English) karaoke platform that runs in the browser. You pick a song, follow synced lyrics and a vocal-melody guide, and, with the microphone on, see your pitch tracked against the melody as you sing. A vocal-range finder helps you discover songs that suit your voice, and an account keeps your favourites, vocal range and past performances. I founded it and built it end to end: product, frontend, backend and cloud infrastructure.

- **Product ownership.** From idea to a live, public service with accounts and email verification.
- **Live audio analysis.** Pitch tracking from the microphone, compared against the reference melody.
- **Cloud architecture.** A serverless backend and content delivery on AWS, behind Cloudflare.

<sub>React · TypeScript · Python · AWS (Lambda, DynamoDB, S3, CloudFront) · Serverless Framework · Cloudflare</sub>

### [Commerse OS](https://github.com/dsiniukov/commerse-os)

*Portfolio project · 2026 · built with AI coding agents* &nbsp; [![CI](https://github.com/dsiniukov/commerse-os/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/dsiniukov/commerse-os/actions/workflows/ci.yml)

An order and inventory back office built to stay correct under concurrent orders and message redelivery. FastAPI records each order and hands it to a Celery worker over RabbitMQ. PostgreSQL is the source of truth, and Redis only caches the dashboard. The repository's decision records, case study and README document the trade-offs and known limits, including at-least-once delivery, no transactional outbox and no authentication. It runs locally with Docker Compose.

- **No overselling.** Ordered `SELECT … FOR UPDATE` locks plus a database `CHECK` constraint, covered by tests that race real PostgreSQL sessions.
- **Idempotent order creation, end to end.** A unique key and a payload fingerprint on the server (a conflicting replay gets `409`), and key reuse in the browser after an ambiguous failure.
- **Safe redelivery.** Late acknowledgements plus attempt fencing under the order's row lock, so a duplicated task never deducts stock twice.
- **CI.** Ruff, ESLint and `tsc`; Pytest against PostgreSQL; Vitest; Cypress against the whole stack with a live broker.

<sub>Python · FastAPI · SQLAlchemy · Alembic · PostgreSQL · RabbitMQ · Celery · Redis · React · TypeScript · Vite · Tailwind CSS · Docker Compose · Nginx · GitHub Actions</sub>

### [Sparse Bayesian learning from scratch](https://github.com/dsiniukov/sparse-modeling-rvm)

*Team project · four authors · 2017–2018* &nbsp; [![tests](https://github.com/dsiniukov/sparse-modeling-rvm/actions/workflows/tests.yml/badge.svg?branch=master)](https://github.com/dsiniukov/sparse-modeling-rvm/actions/workflows/tests.yml)

Relevance vector machines (EM, direct differentiation and sequential sparse Bayesian learning) and support vector machines (C-, ε- and ν-variants), implemented from scratch in NumPy and SciPy for regression and classification, with comparison experiments. In 2026 I brought the codebase under a pytest suite and CI and documented its known limitations.

<sub>Python · NumPy · SciPy · pytest · GitHub Actions</sub>

### [Data-intensive computing](https://github.com/dsiniukov/data_intensive_computing)

*Academic coursework · two-person team · KTH, 2018* &nbsp; [![CI](https://github.com/dsiniukov/data_intensive_computing/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/dsiniukov/data_intensive_computing/actions/workflows/ci.yml)

Batch, streaming and graph processing: Hadoop MapReduce into HBase, Kafka into stateful Spark Streaming into Cassandra, and GraphX. The capstone streams tweets through Spark, scores sentiment with Stanford CoreNLP, adds cryptocurrency price data and indexes the results into Elasticsearch for Kibana dashboards. The original code is kept compiling in CI on a pinned toolchain.

<sub>Scala · Java · Apache Spark · Kafka · Cassandra · Hadoop · HBase · Elasticsearch · Kibana</sub>

### [Python import lab](https://github.com/dsiniukov/python-import-lab)

*Technical deep dive · 2026* &nbsp; [![Tests](https://github.com/dsiniukov/python-import-lab/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/dsiniukov/python-import-lab/actions/workflows/tests.yml)

A reproducible lab showing how `from services import process` can bind a function in one run and a module in another, depending only on whether something else imported the submodule first. It traces the behaviour into CPython's import system, compares fixes, and adds a guard test that catches the collision. Every scenario runs in a fresh interpreter, tested on Python 3.9, 3.11, 3.13 and 3.14.

<sub>Python standard library (importlib, ast) · unittest · GitHub Actions</sub>

### More on GitHub

- [bert-base-ner](https://github.com/dsiniukov/bert-base-ner): a small personal demo of named entity recognition with a pretrained BERT model from Hugging Face Transformers, with results streamed through Redis Streams.
- [RL-course-work](https://github.com/dsiniukov/RL-course-work): KTH reinforcement learning labs, done as a team in 2018. Dynamic programming (including value iteration), Q-learning, SARSA and a DQN agent for CartPole.

## Research interests

Topics I keep coming back to, from my research and coursework at KTH onward:

- Recommender systems and deep learning (ongoing research)
- Natural language processing and transformer models
- Information retrieval and retrieval-augmented generation
- Data-intensive and distributed computing
- Experimental design and offline evaluation

## How I work

- **Make contracts explicit.** API schemas, state transitions and idempotency rules are written down, not implied.
- **Design for partial failure.** Retries, duplicate messages and timeouts are normal operating conditions, not edge cases.
- **Let the database guarantee invariants.** Constraints and transactions come first; application-level checks come second.
- **Test the failure modes.** Races, redelivery and ambiguous responses get tests, not just the happy path.
- **Record decisions.** Short decision records that list the alternatives considered and the limits accepted.
- **Be open about AI tools.** I work with AI coding agents and say so; specifications, tests and CI decide whether the result is correct.

## Contact

I'm glad to talk about system design, applied machine learning, technical collaboration or a product you're building.

[![GitHub](assets/contact/github.svg)](https://github.com/dsiniukov)
[![LinkedIn](assets/contact/linkedin.svg)](https://www.linkedin.com/in/dsiniukov/)
[![siniukov.com](assets/contact/website.svg)](https://siniukov.com)
[![Email: dmytro@siniukov.com](assets/contact/email.svg)](mailto:dmytro@siniukov.com)
