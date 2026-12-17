# 3. Process Maps (as-is vs to-be)

GitHub renders these Mermaid diagrams automatically. To make BPMN versions, recreate them in draw.io.

## As-is: dispute handling (problems highlighted)
```mermaid
flowchart TD
    A[Customer raises dispute<br/>phone / branch / app] --> B[Agent logs case<br/>free-text notes]
    B --> C{Evidence complete?}
    C -- Yes, 53% --> E[Case joins queue<br/>first-in, first-out]
    C -- No, 47% --> D[Analyst emails customer<br/>manual, later] --> D2[Wait for evidence<br/>no tracking] --> E
    E --> F[Analyst reviews case]
    F --> G{Within deadline?}
    G -- No --> L[Loss: deadline missed]
    G -- Yes --> H[Submit to scheme / decide]
    H --> I{Evidence sufficient?}
    I -- No --> M[Loss: insufficient evidence]
    I -- Yes --> J[Outcome recorded]
    style D fill:#f8d7da
    style D2 fill:#f8d7da
    style E fill:#f8d7da
    style L fill:#f8d7da
    style M fill:#f8d7da
```
**Bottlenecks:** (1) no evidence checklist at intake, (2) manual and late evidence chasing, (3) FIFO queue ignores deadline risk, (4) no deadline alerts.

## To-be: improved process
```mermaid
flowchart TD
    A[Customer raises dispute] --> B[Guided intake form<br/>reason-specific checklist FR-01]
    B --> C{Mandatory evidence complete?}
    C -- No --> D[Automated evidence request<br/>reminders day 3 and 7, FR-02]
    D --> E{Evidence received?}
    E -- No, near deadline --> F[Escalate to team leader FR-04]
    E -- Yes --> G
    C -- Yes --> G[Risk score calculated FR-03]
    F --> G
    G --> H[Priority queue<br/>sorted by deadline risk]
    H --> I[Analyst reviews case]
    I --> J[Decision / scheme submission]
    J --> K[Outcome recorded with audit trail FR-05]
    K --> L[Daily dashboard FR-06]
    style B fill:#d4edda
    style D fill:#d4edda
    style G fill:#d4edda
    style H fill:#d4edda
    style F fill:#d4edda
```
