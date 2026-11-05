# NairaIQ Financial Profile Generation Workflow

This workflow shows how NairaIQ turns a user's financial information into a
stored financial profile and analytics snapshot.

```mermaid
flowchart TD
    A[User submits financial information] --> B[Authenticate request]
    B --> C[Validate onboarding data]
    C --> D[Extract financial features]
    D --> E[Evaluate financial rules]
    E --> F[Calculate pressure score]
    F --> G[Create feature vector]
    G --> H[Save financial profile]
    H --> I[Generate analytics snapshot]
    I --> J[Return profile ID]
```

The workflow is handled by the onboarding API and `ProfileEngine`.
