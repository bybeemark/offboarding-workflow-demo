# Employee Offboarding Automation

A Python-based workflow simulation designed to automate repetitive employee offboarding tasks, validate termination requests, and verify account deactivation across multiple fictional systems.

**Project Status:** In Development

## Why I Built It

While working in IT support, I noticed how frequently employee offboarding required repetitive manual tasks across multiple systems.

Each request involved reviewing information, verifying authorization, locating employee accounts, removing access, and confirming that the necessary changes had been completed.

I wanted to explore how Python could automate these processes while maintaining accuracy, security, and human oversight.

This project also provided an opportunity to apply programming concepts I was learning in school to a real-world business problem.

---

## Key Features

- **Ticket Validation** – Checks incoming requests for missing or invalid information.
- **Authorization Verification** – Confirms that a request has been marked as authorized before proceeding.
- **Time Validation** – Prevents premature execution of scheduled offboarding requests.
- **Account Lookup** – Searches fictional systems for matching employee accounts.
- **Account Deactivation** – Simulates disabling access across multiple systems.
- **Verification** – Confirms that simulated account changes were successful.
- **Exception Handling** – Captures individual system failures while allowing independent tasks to continue.
- **Execution Summary** – Reports the outcome of each simulated operation.

---

## How It Works

```mermaid
flowchart TD
    A[Receive Offboarding Ticket] --> B[Validate Required Information]
    B --> C{Authorized and Effective?}
    C -->|No| D[Stop and Flag for Review]
    C -->|Yes| E[Generate Action Plan]
    E --> F[Process Directory Account]
    E --> G[Process Application Account]
    F --> H[Verify Directory Status]
    G --> I[Verify Application Status]
    H --> J[Generate Execution Summary]
    I --> J
```

The workflow is designed around independent system operations so that individual failures can be identified and reported without unnecessarily interrupting other tasks.

---

## Technologies and Programming Concepts

| Technology or Concept | Application |
|---|---|
| Python | Core application logic |
| Dictionaries | Ticket and account data |
| Functions | Modular workflow operations |
| Conditional Logic | Validation and decision-making |
| Exception Handling | Error management and failure isolation |
| Datetime | Effective time validation |
| Git and GitHub | Version control and project management |

---

## Development Approach

I personally wrote the original Python implementation for this project.

I used ChatGPT as a programming tutor throughout development, receiving step-by-step guidance on how to structure the application, implement individual lines of code, and understand unfamiliar programming concepts.

I also used OpenAI Codex to test the implementation, identify bugs, and evaluate how the program handled different scenarios.

My goal was to develop my own programming abilities while building a practical solution to a problem I encountered through my work in IT.

### What I've Learned

- Breaking down complex business processes into individual programming tasks.
- Designing reusable functions and modular workflows.
- Validating information before executing consequential operations.
- Handling exceptions and unexpected system behavior.
- Testing software against different scenarios.
- Separating business logic from individual system operations.
- Considering security and privacy throughout development.

---

## Security and Privacy

This repository contains a generalized demonstration using entirely fictional employee records and simulated systems.

- No real employee information.
- No production system connections.
- No authentication credentials.
- No actual account modifications.
- No live enterprise integrations.

All simulated account changes occur in memory and are discarded when the program exits.

Communications and physical access tasks are represented as planned actions only.

---

## Running the Project

### Requirements

- Python 3.7 or newer
- No external packages required

### Installation

```bash
git clone https://github.com/bybeemark/offboarding-workflow-demo.git
cd offboarding-workflow-demo
```

### Execute the Simulation

```bash
python main.py
```

The program processes an embedded fictional offboarding ticket and displays the simulated workflow results in the terminal.

---

## Future Development

- [ ] Expand automated testing and validation scenarios.
- [ ] Support external JSON ticket files.
- [ ] Develop simulated REST API integrations.
- [ ] Implement structured audit logging.
- [ ] Build a graphical workflow dashboard.
- [ ] Introduce configurable approval workflows.
- [ ] Explore AI-assisted interpretation of unstructured ticket information.
- [ ] Explore authorized enterprise integrations in a controlled test environment.

## Long-Term Vision

My goal is to better understand how software and artificial intelligence can improve enterprise operations by reducing repetitive administrative work, improving consistency, and allowing IT professionals to focus on more complex problems.

I am particularly interested in combining traditional software automation with AI-assisted workflows while maintaining appropriate security controls and human oversight.

---

## About the Developer

**Mark Bybee**

Computer Science student at Brigham Young University with interests in:

- AI Solutions Engineering
- Forward Deployed Engineering
- Software Engineering
- Applied Artificial Intelligence
- Business Process Automation

I enjoy identifying real-world problems and exploring how software and artificial intelligence can solve them.

[GitHub Profile](https://github.com/bybeemark)
