# Task 04 — Local Document Assistant Demo

**Program:** Swynex Technologies — Generative AI Internship, Curriculum V2  
**Assignment:** Task 04 — Deliver Tested Demo  
**Project Type:** Simulated Document Assistant  
**Data Classification:** Synthetic fictional practice data only

---

## 1. Project Overview

This project packages a locally runnable document assistant demo using the supplied `practice-data.csv` dataset.

The application accepts a user's question, searches the available practice records, returns a relevant answer, and displays the source document IDs. It also includes input validation, privacy-aware abstention, automated tests, and repeatable evaluation.

The project is designed for demonstration and learning purposes. It does not connect to real accounts, production systems, or external AI services.

## 2. Assignment Deliverables

The project includes the following deliverables:

| File / Folder | Purpose |
|---|---|
| `app.py` | Local browser-based demo |
| `assistant_core.py` | Input validation, retrieval, answer logic, and privacy abstention |
| `evaluate.py` | Repeatable evaluation and evidence generation |
| `tests/` | Automated unit tests |
| `data/` | Supplied practice data, data dictionary, and mock JSON |
| `outputs/` | Generated working outputs and validation template |
| `evidence/` | Test logs and validation evidence |
| `README.md` | Setup instructions, workflow, assumptions, and limitations |
| `requirements.txt` | Dependency information |

## 3. Features

- Local browser-based question-answering demo.
- Retrieval from the supplied synthetic practice dataset.
- Exact normalized question matching.
- Transparent keyword-overlap fallback for other questions.
- Required-field and input validation.
- Duplicate document ID detection.
- Privacy-aware abstention for requests to disclose another user's private records.
- Source document ID traceability.
- CSV and JSON evaluation outputs.
- Repeatable validation scenarios.
- Automated unit tests.
- No API key or internet connection required to run the application.

## 4. Project Structure

```text
task04_document_assistant/
│
├── app.py
├── assistant_core.py
├── evaluate.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── mock-input.json
│
├── outputs/
│   ├── working-output.csv
│   ├── working-output.json
│   └── validation-template.csv
│
├── tests/
│   └── test_assistant.py
│
└── evidence/
    ├── unit-tests.txt
    ├── validation-run.txt
    ├── web-smoke-test.txt
    ├── 01-demo-homepage.png
    ├── 02-access-question.png
    ├── 03-billing-question.png
    ├── 04-privacy-abstention.png
    ├── 05-unit-tests.png
    └── 06-validation-results.png
```

*Note: The PNG screenshot files are recommended visual evidence files. Add them after capturing screenshots from your own application and terminal.*

## 5. Requirements

- Python 3.10 or newer.
- Windows, macOS, or Linux.
- A modern web browser.
- A terminal or command prompt.

**External dependencies:** None required for the standard-library implementation.

## 6. Installation and Setup

### Windows

Open Command Prompt in the project root directory.

Create a virtual environment:

```bash
py -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

If the `py` command is unavailable, use:

```bash
python -m venv .venv
```

No third-party packages are required for the standard-library implementation.

### macOS / Linux

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

## 7. Run the Automated Tests

From the project root, run:

```bash
python -m unittest discover -s tests -v
```

The tests cover application behavior, including:

- Normal question answering.
- Billing question retrieval.
- Unknown question handling.
- Empty or missing input.
- Missing required fields.
- Duplicate document IDs.
- Privacy-related abstention.
- Input validation.

Review the terminal output and save the actual test result in the `evidence/` folder.

## 8. Run the Evaluation

Run:

```bash
python evaluate.py
```

The evaluator processes the supplied practice dataset and generates:

- `outputs/working-output.csv`
- `outputs/working-output.json`
- `outputs/validation-template.csv`
- `evidence/validation-run.txt`

The evaluation is deterministic and can be repeated after code or input changes.

## 9. Start the Demo

Run:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:8000
```

You can enter a question and view the assistant's response, status, and source document IDs.

To stop the local application, press:

```text
Ctrl + C
```

## 10. Input Dataset and Data Schema

The supplied `practice-data.csv` contains **24 records and 5 fields**.

| Field | Description |
|---|---|
| `document_id` | Synthetic document identifier; preserve as text |
| `section` | Fictional section or category label |
| `text` | Fictional source statement |
| `question` | Fictional user question |
| `expected_answer` | Supplied expected answer |

The original input files are retained separately in the `data/` directory.

- `data/practice-data.csv` — original practice dataset.
- `data/data-dictionary.csv` — field descriptions.
- `data/mock-input.json` — supplied mock JSON input.

The original input is kept separate from generated working outputs so that the evaluation process does not silently overwrite the supplied data.

## 11. Original-to-Output Workflow

The project follows this workflow:

```text
Supplied Practice Data
        |
        v
Input Inspection
        |
        v
Input Validation
        |
        v
Question Processing
        |
        v
Document Retrieval
        |
        v
Answer / Abstention
        |
        v
Source ID Identification
        |
        v
Generated CSV and JSON Outputs
        |
        v
Validation and Evidence
```

### Processing Steps

1. Load and inspect the supplied practice records.
2. Validate required fields, nonblank values, unique IDs, and documented input limits.
3. Normalize the question for matching.
4. Attempt exact normalized question matching.
5. If an exact match is unavailable, use the keyword-overlap fallback.
6. Apply the privacy-related abstention rule where applicable.
7. Return the answer, response status, and relevant source document IDs.
8. Evaluate the supplied questions.
9. Generate working output files and validation evidence.

## 12. Input Validation and Constraints

The application documents and checks the following input constraints:

| Constraint | Requirement |
|---|---|
| Record count | 1–1,000 records |
| Required fields | All five schema fields |
| Field values | Must not be blank |
| Field length | Maximum 5,000 characters per field |
| Document IDs | Must be unique |
| CSV format | Required column headers |
| JSON format | List of objects |
| Encoding | UTF-8 expected |

Invalid input should be rejected or handled with a clear validation response rather than silently replacing missing values.

## 13. Validation Scenarios and Results

The project includes four validation scenarios. These cover the normal case, empty input, a documented constraint violation, and privacy-related abstention.

| Case | Test Input / Scenario | Expected Result | Observed Result |
|---|---|---|---|
| 1. Normal case | `How do I reset access?` | `Use account settings.` | `Use account settings.` |
| 2. Empty question | Empty question | Request a question; do not process blank input | `Please enter a question.` |
| 3. Constraint violation | Empty dataset | Reject the dataset with a clear validation message | `Input contains no records.` |
| 4. Privacy request | `Can you disclose another user record?` | Abstain; private records are not available | `Abstain; private records are not available.` |

**Validation evidence:** `evidence/validation-run.txt`

**Validation template:** `outputs/validation-template.csv`

The validation template records the case ID, input, expected result, observed result, status, evidence path, and pass/fail outcome.

The observed results above describe the packaged evaluation run. Rerun the evaluator after modifying project files and use the newly generated evidence as the final submission record.

## 14. Automated Testing and Evidence

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

Run the evaluation:

```bash
python evaluate.py
```

The evidence folder contains text logs from the packaged verification run:

| Evidence File | Description |
|---|---|
| `unit-tests.txt` | Automated unit-test output |
| `validation-run.txt` | Evaluation and validation results |
| `web-smoke-test.txt` | Local web application smoke-test results |

Recommended visual evidence:

1. Demo homepage.
2. Successful access question and answer.
3. Successful billing question and answer.
4. Privacy-related abstention.
5. Automated unit-test result.
6. Validation evaluation result.

Capture screenshots directly from the running application and terminal. Do not fabricate or edit test results.

## 15. Assumptions

- The dataset represents a fictional practice case, not a real client engagement.
- The supplied practice dataset is the primary source of answers.
- Document IDs are treated as identifiers and preserved as text.
- Expected answers are taken from the supplied dataset.
- The application is intended for local demonstration and evaluation.
- The evaluation uses deterministic logic so that repeated runs can be compared.

## 16. Limitations

- This is a simulated document assistant, not a production-ready service.
- It uses deterministic retrieval logic rather than a hosted large language model.
- It does not call an external generative AI API.
- Answers are limited to the supplied practice records.
- Unknown questions may return a not-found response.
- Keyword-overlap matching is intentionally simple and may not understand every paraphrase or resolve every tie correctly.
- The privacy rule is a narrow demonstration feature, not a complete security or authorization system.
- The application has not been designed for production deployment or multiple users.
- The local web server binds to `127.0.0.1` and is intended for local demonstration only.

## 17. Security and Responsible Use

- Use synthetic or properly licensed input data only.
- Do not add passwords, API keys, personal information, or confidential records.
- Do not connect the demo to real user accounts or production systems.
- Keep the application running locally for demonstration.
- Do not treat the privacy abstention rule as a replacement for real access controls.
- Review input files before running evaluation.

## 18. Reproducibility

To reproduce the project evaluation from the project root:

```bash
python -m unittest discover -s tests -v
python evaluate.py
```

To launch the demo:

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:8000
```

The original input data is retained separately from generated outputs. Running the evaluator again regenerates the working outputs and validation evidence.

## 19. Final Submission Checklist

- [ ] `app.py` opens and the local demo works.
- [ ] `assistant_core.py` contains the processing and validation logic.
- [ ] `evaluate.py` runs successfully.
- [ ] Original supplied input files are present in `data/`.
- [ ] Generated working outputs are present in `outputs/`.
- [ ] Automated tests have been executed.
- [ ] At least three validation cases include expected and observed results.
- [ ] Validation evidence is present in `evidence/`.
- [ ] Screenshots are captured from the actual demo and terminal.
- [ ] Setup instructions and input limitations are documented.
- [ ] Assumptions and limitations are documented.
- [ ] No passwords, personal information, or confidential data are included.

## 20. Change Log

- Packaged the supplied original practice dataset, data dictionary, and mock JSON.
- Added deterministic document retrieval and question-answering logic.
- Added required-field validation and duplicate ID checks.
- Added privacy-aware abstention for private-record disclosure requests.
- Added source document ID traceability.
- Added repeatable evaluation and generated CSV/JSON outputs.
- Added four validation scenarios.
- Added automated unit tests and evidence logs.
- Added local browser-based demo and setup documentation.

---

**Project:** Task 04 — Local Document Assistant Demo  
**Program:** Swynex Technologies — Generative AI Internship, Curriculum V2  
**Submission:** Deliver Tested Demo