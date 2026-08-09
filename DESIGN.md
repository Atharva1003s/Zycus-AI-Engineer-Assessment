# Design Note

## 1. Failure Modes

The solution can fail in production in three main ways: external LLM/API failures, retrieval or knowledge-base failures, and incorrect or incomplete model outputs.

### 1.1 LLM/API Failure

The application depends on an external Gemini API for generating ticket classifications and account-health analysis. API quota exhaustion, rate limits, temporary service failures, or network errors can cause requests to fail.

This is detected through API exceptions and HTTP errors such as `429 RESOURCE_EXHAUSTED`. The evaluation harness also detects quota errors and stops making unnecessary additional API calls instead of repeatedly retrying failed requests.

As a mitigation, the system can use retry with exponential backoff for temporary failures, cache successful results, and provide a fallback model or controlled fallback response when the primary model is unavailable. Production deployments should also use monitoring and API usage limits.

### 1.2 Retrieval / Knowledge-Base Failure

Task 1 uses a local FAISS vector store to retrieve relevant knowledge-base information. Retrieval can fail if the index is missing, corrupted, outdated, or if the query does not retrieve the correct document.

This can be detected through file-loading errors, retrieval exceptions, and evaluation failures where the expected knowledge-base article is not returned.

The system can mitigate this by validating the FAISS index during startup, maintaining versioned knowledge-base indexes, periodically rebuilding the index when source documents change, and returning a clear "No matching solution found" response when retrieval confidence is insufficient instead of inventing an answer.

### 1.3 Incorrect or Incomplete LLM Output

An LLM may return an incomplete response, incorrect classification, or output that does not follow the expected JSON structure. This can cause incorrect product, category, priority, or account-health information.

The evaluation harness validates expected fields against the generated output. Missing fields or invalid JSON are treated as failures rather than silently being accepted.

In production, this can be mitigated using structured output schemas, JSON validation, controlled prompts, confidence thresholds, deterministic settings where appropriate, and human review for high-risk cases such as P1 incidents or strong churn signals.

---

## 2. Latency vs Quality

One concrete trade-off in the solution is the use of retrieval-augmented generation for Task 1. The system performs local FAISS similarity search before generating the final response. This adds a small amount of processing compared with sending the ticket directly to the LLM, but it improves response quality by grounding the model in the available knowledge base.

The system also uses a relatively capable Gemini model for reasoning and classification. This provides better output quality but introduces external API latency.

If latency became the hard constraint, I would reduce the amount of context sent to the model, retrieve only the top few most relevant documents, use a faster/smaller model for straightforward classification, and perform deterministic rule-based classification for simple cases such as obvious billing issues or known priority patterns. More complex tickets could still be routed to the larger model.

This would create a hybrid architecture where fast deterministic processing handles simple cases and the LLM handles cases requiring deeper reasoning.

---

## 3. Data Sensitivity

Ticket and account information can contain sensitive business information and personally identifiable information (PII). The design therefore avoids sending unnecessary data to external APIs.

For Task 1, only the information required for ticket analysis is passed to the model, while knowledge-base retrieval is performed locally using the FAISS vector store. For Task 2, the account information required to generate the account-health analysis is used as the input context.

In a production deployment, additional protection would be required before sending data to an external LLM. PII such as names, email addresses, phone numbers, and other identifying information should be detected and redacted or tokenized whenever it is not required for the task.

API keys are stored in environment variables rather than source code, and `.env` files containing real credentials must never be committed to GitHub. Access to ticket and account datasets should also be restricted using appropriate authentication and authorization controls.

For highly sensitive deployments, an organization could use a private/self-hosted model or an enterprise LLM deployment with appropriate data-retention and privacy controls.

---

## 4. Scaling

With 10× the current ticket volume, the first limitation would likely be LLM API throughput and latency rather than the local FAISS retrieval itself. Making an individual LLM request for every ticket can quickly increase API usage, processing time, and cost.

The current evaluation harness processes test cases sequentially, which is appropriate for a small evaluation set but would not be ideal for large production workloads.

At scale, the system should separate ingestion, retrieval, and LLM processing into independent components. Incoming tickets could be placed into a queue and processed by multiple workers. Successful LLM results could be cached to avoid repeated processing of identical or unchanged tickets.

The FAISS index can continue to provide fast local similarity search, although it would need periodic updates as the knowledge base grows. For significantly larger datasets, the vector store could be moved to a managed or distributed vector database.

Monitoring should track API latency, failure rates, token usage, queue length, retrieval quality, and model accuracy. Rate limiting and controlled concurrency would prevent the system from exceeding provider quotas.

Overall, the architecture can scale by increasing worker capacity and separating the LLM workload from the API-facing application, while caching and retrieval reduce unnecessary model calls.