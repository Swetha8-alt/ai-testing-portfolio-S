# Agentic AI Testing Framework
### AI-Powered Test Case Generation, Automation, Execution & Agent Validation

## 1. Project Overview

The **Agentic AI Testing Framework** is an AI-driven quality engineering solution that uses multiple specialized AI agents to automate the software testing lifecycle.

The framework uses AI agents to understand application requirements, generate test cases, create Playwright automation scripts, review generated code, execute tests, and analyze execution results.

It also includes a dedicated AI Agent Validation Framework to evaluate the accuracy, reliability, consistency, security, and performance of AI-generated outputs.

### Project Objectives

- Automate requirement analysis using AI agents.
- Generate functional, negative, boundary, and regression test cases.
- Generate Playwright automation scripts using AI.
- Automatically review and validate generated automation code.
- Execute approved automation scripts.
- Analyze test failures and classify potential defects.
- Evaluate AI agent outputs using golden datasets.
- Integrate the complete workflow with Azure DevOps CI/CD.

---

## 2. Agentic AI Architecture

The framework uses LangGraph to orchestrate multiple specialized AI agents.

```text
              Azure DevOps / Jira
                      |
                      v
              LangGraph Orchestrator
                      |
                      v
          1. Requirement Analysis Agent
                      |
                      v
          2. Test Case Generation Agent
                      |
                      v
          3. Automation Code Generation Agent
                      |
                      v
          4. Code Review Agent
                      |
                Approval Check
                 /         \
              Pass         Fail
               |             |
               v             v
          5. Execution    Code Rework
              Agent
               |
               v
          6. Result Analysis Agent
               |
               v
          Execution Report
               |
               v
          Azure DevOps CI/CD

       AI AGENT VALIDATION FRAMEWORK
       - Unit Testing
       - Integration Testing
       - End-to-End Testing
       - Golden Dataset Evaluation
       - Security Testing
       - Performance Testing
```

---

## 3. AI Agents and Responsibilities

### Agent 1: Requirement Analysis Agent

**File:** `agents/requirement_agent.py`

Responsibilities:

- Fetch user stories from Azure DevOps or Jira.
- Analyze business requirements.
- Extract acceptance criteria.
- Identify functional requirements.
- Identify missing or ambiguous requirements.
- Identify positive, negative, and boundary test scenarios.

Output: Structured requirement analysis in JSON format.

### Agent 2: Test Case Generation Agent

**File:** `agents/test_case_agent.py`

Responsibilities:

- Generate test cases from analyzed requirements.
- Generate positive test scenarios.
- Generate negative test scenarios.
- Generate boundary and regression scenarios.
- Assign test case IDs and priorities.
- Maintain traceability between requirements and test cases.

Output: `test_cases/generated_test_cases.json`

### Agent 3: Automation Code Generation Agent

**File:** `agents/automation_agent.py`

Responsibilities:

- Read approved test cases.
- Generate Playwright automation scripts.
- Generate appropriate locators and assertions.
- Generate reusable automation methods.
- Follow coding standards and framework conventions.

Output: Playwright TypeScript automation scripts.

### Agent 4: Code Review Agent

**File:** `agents/code_review_agent.py`

Responsibilities:

- Validate generated automation code.
- Check locator quality.
- Validate assertions.
- Identify hardcoded waits.
- Check coding standards.
- Identify potentially unsafe code.
- Approve scripts or request corrections.

Output: Code review report.

### Agent 5: Test Execution Agent

**File:** `agents/execution_agent.py`

Responsibilities:

- Execute approved Playwright scripts.
- Collect passed and failed test results.
- Capture screenshots and execution traces.
- Collect execution duration.
- Generate HTML execution reports.

Output: Test execution report.

### Agent 6: Result Analysis Agent

**File:** `agents/result_analysis_agent.py`

Responsibilities:

- Analyze failed test cases.
- Identify possible root causes.
- Classify failures.
- Identify potential application defects.
- Identify automation and environment issues.
- Generate defect reports.

Output: AI-generated test analysis report.

---

## 4. Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Agent Framework | LangGraph |
| LLM Integration | GPT / Claude / Ollama |
| Agent Development | LangChain |
| Data Validation | Pydantic |
| UI Automation | Playwright |
| Automation Language | TypeScript |
| Agent Unit Testing | Pytest |
| AI Evaluation | DeepEval |
| API Integration | REST API |
| Requirement Management | Azure DevOps / Jira |
| CI/CD | Azure DevOps Pipelines |
| Reporting | Playwright HTML / Allure |
| Secret Management | Azure Key Vault |

---


## 6. Installation and Setup

### Prerequisites

- Python 3.10 or above
- Node.js and npm
- Git
- VS Code
- LLM API access or locally installed Ollama
- Azure DevOps access (optional for local demonstration)

### Step 1: Clone the repository

```bash
git clone <gitrepo-url>
cd Agentic-AI-Testing
```

### Step 2: Create Python virtual environment

```bash
python -m venv venv
```

Activate the environment:

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Python dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install Playwright

```bash
npm init playwright@latest
npx playwright install
```

### Step 5: Configure environment variables

Create a `.env` file:

```env
LLM_PROVIDER=ollama
OLLAMA_MODEL=llama3.1:8b
OLLAMA_BASE_URL=http://localhost:11434

AZURE_DEVOPS_ORG=
AZURE_DEVOPS_PROJECT=
AZURE_DEVOPS_PAT=
```

Never commit API keys, passwords, or personal access tokens to GitHub.

---

## 7. Execution Workflow

### Step 1: Provide requirements

Provide a user story through Azure DevOps or a local JSON file.

Example:

```json
{
  "story_id": "US101",
  "title": "Add Todo Item",
  "description": "User should be able to add a new task",
  "acceptance_criteria": [
    "User can enter a task",
    "User can add a task using Enter",
    "New task should appear in the list",
    "Empty tasks should not be added",
    "Multiple tasks should be supported"
  ]
}
```

### Step 2: Execute AI agents

```bash
python main.py
```

The orchestrator executes the agents in the configured workflow.

### Step 3: Generate test cases

The Test Case Generation Agent generates structured test cases.

Example:

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC001 | Add valid task | Task appears |
| TC002 | Add task using Enter | Task appears |
| TC003 | Submit empty task | Task is not added |
| TC004 | Add multiple tasks | All tasks appear |

### Step 4: Generate automation scripts

The Automation Agent converts approved test cases into Playwright TypeScript scripts.

### Step 5: Review and execute scripts

The Code Review Agent validates generated scripts.

Approved scripts are executed using:

```bash
npx playwright test
```

### Step 6: Generate execution report

```bash
npx playwright show-report
```

The Result Analysis Agent analyzes failures and generates an additional AI-based report.

---

## 8. AI Agent Validation Framework

Validating AI agents is as important as validating the application.

The framework implements multiple levels of validation.

### 8.1 Unit Testing

Validate individual agent functionality.

Examples:

- Requirement extraction.
- Test case generation.
- JSON schema validation.
- Automation code generation.
- Result parsing.

Execution:

```bash
pytest tests/unit -v
```

### 8.2 Functional Testing

Validate whether agents perform their assigned responsibilities correctly.

Example:

Requirement: Empty tasks should not be added.

Expected: Test Case Generation Agent generates a negative test case for empty input.

### 8.3 Integration Testing

Validate communication between agents.

Examples:

- Requirement Agent to Test Case Agent.
- Test Case Agent to Automation Agent.
- Automation Agent to Code Review Agent.
- Execution Agent to Result Analysis Agent.

Execution:

```bash
pytest tests/integration -v
```

### 8.4 End-to-End Testing

Validate the complete workflow from requirement ingestion to final execution reporting.

### 8.5 Golden Dataset Evaluation

Use predefined requirements and expected outputs to evaluate AI-generated results.

Evaluation metrics:

| Metric | Purpose |
|---|---|
| Relevance | Are generated test cases relevant? |
| Coverage | Are acceptance criteria covered? |
| Correctness | Are expected results correct? |
| Completeness | Are important scenarios missing? |
| Hallucination | Are unsupported business rules introduced? |
| Consistency | Are results reliable across repeated runs? |
| Schema Validity | Does output follow the expected JSON schema? |

### 8.6 Security Testing

Validate:

- Prompt injection protection.
- API credential protection.
- Unauthorized tool access.
- Generated code execution restrictions.
- Data leakage prevention.
- Tool permission validation.
- Agent loop and resource limits.

### 8.7 Performance Testing

Measure:

- Agent response time.
- Test case generation time.
- Automation generation time.
- Workflow execution time.
- LLM token consumption.
- Concurrent agent execution behavior.

---

## 9. Evaluation Metrics

The following metrics can be used to measure agent quality.

| Metric | Description |
|---|---|
| Requirement Coverage | Percentage of requirements covered by generated test cases |
| Script Acceptance Rate | Percentage of generated scripts approved without correction |
| Script Compilation Rate | Percentage of generated scripts passing compilation |
| Agent Success Rate | Percentage of successful agent executions |
| Failure Classification Accuracy | Accuracy of agent failure classification |
| Hallucination Rate | Frequency of unsupported generated information |
| Average Response Time | Average agent response duration |

These metrics should be calculated using labelled evaluation data and recorded across model or prompt versions.

---

## 10. CI/CD Integration

The framework can be integrated with Azure DevOps Pipelines.

Proposed pipeline:

```text
Code Checkout
     |
     v
Install Dependencies
     |
     v
Run Agent Unit Tests
     |
     v
Run Agent Evaluation
     |
     v
Generate Automation Scripts
     |
     v
Validate Generated Code
     |
     v
Human / Policy Approval
     |
     v
Execute Playwright Tests
     |
     v
Publish Test Results
     |
     v
Generate AI Analysis Report
```

Pipeline execution should use protected credentials, controlled environments, and explicit approval gates for sensitive actions.

---

## 11. Expected Project Deliverables

- Multi-agent testing architecture.
- Requirement analysis automation.
- AI-generated test case repository.
- Playwright automation scripts.
- AI-based code review reports.
- Automated test execution reports.
- AI failure analysis reports.
- Golden dataset evaluation framework.
- Agent quality and reliability metrics.
- Azure DevOps CI/CD integration.

---

## 12. Key Learning Outcomes

By implementing this project, you will gain practical experience in:

1. Agentic AI architecture.
2. Multi-agent orchestration using LangGraph.
3. LLM integration using GPT, Claude or Ollama.
4. AI-driven test case generation.
5. AI-driven Playwright automation.
6. AI agent evaluation and validation.
7. Prompt engineering and hallucination detection.
8. Testing AI-generated code.
9. AI security and responsible agent execution.
10. CI/CD integration for AI-powered testing.

---

## 13. Future Enhancements

- RAG-based requirement retrieval.
- Self-healing automation suggestions.
- AI-based test prioritization.
- Autonomous regression test selection.
- MCP integration with Azure DevOps and Playwright.
- Agent observability and audit trails.
- Human-in-the-loop approval workflows.
- Multi-model evaluation and comparison.

---

## 14. Conclusion

The Agentic AI Testing Framework demonstrates how AI agents can collaborate to automate different stages of the software testing lifecycle.

Instead of using AI only to generate test scripts, this project demonstrates an end-to-end autonomous testing workflow covering requirement analysis, test case generation, automation development, code review, execution, and result analysis.

It also demonstrates how AI agents themselves can be validated through structured testing, golden datasets, LLM evaluation, security testing, and performance measurement.

**Project Focus:** AI-Driven Quality Engineering | Agentic AI | LangGraph | Playwright | Python | Azure DevOps | LLM Evaluation