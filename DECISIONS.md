
# Design Decisions

## 1. Lender Requirements Prioritized

The following lender criteria were prioritized:
- Minimum FICO score
- Years in business
- Loan amount limits
- Equipment type restrictions

These criteria were chosen because they appeared consistently across multiple lender guideline documents.

---

## 2. Policy Modeling Approach

Instead of hard-coding lender logic, policies are stored as generic rules with:
- field
- operator
- value
- hard vs soft classification
- weight
- reason

This allows:
- New rules to be added without code changes
- Consistent evaluation across lenders
- Clear explanations for eligibility decisions

---

## 3. Handling Non-Standard Guideline PDFs

Lender guideline PDFs vary significantly in structure and language.
Rather than forcing a single parsing strategy, the system:

- Stores guideline PDFs as raw inputs
- Optionally extracts text
- Uses a human-in-the-loop process to normalize rules

This avoids incorrect assumptions and supports explainability.

---

## 4. Simplifications Made

- Personal guarantor and business credit data were flattened into rule fields
- Automated PDF-to-rule extraction was not implemented
- Workflow orchestration (Hatchet) was not added
- Frontend was built with JavaScript instead of TypeScript
- MySQL was used instead of PostgreSQL for local development

These simplifications were made to focus on core system design and correctness.

---

## 5. Underwriting Design Choice

Underwriting is triggered using only a loan_request_id.
All required data is fetched from the database.

This ensures:
- Deterministic evaluations
- Auditability
- No inconsistent client-side inputs

---

## 6. What I Would Add With More Time

- Automated PDF text extraction with admin review
- Parallel lender evaluation using background workers
- Fully normalized guarantor and business credit models
- TypeScript migration for frontend
- Rule versioning and audit history
- Admin UI for reviewing guideline documents
