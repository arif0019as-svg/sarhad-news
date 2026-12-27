# SARHAD NEWS CMS Admin Dashboard
Open `admin.html`. First sign-in: choose role (Founder holds all), name Muhammad Arif, set local access code.
Workflow DRAFT → UNDER REVIEW → APPROVED → PUBLISHED (+ REJECTED/ARCHIVED/SCHEDULED). Unapproved cannot publish. Journalist cannot approve/publish.
Persistent localStorage: articles, audit, revisions, approvals, comments, corrections. Published sync to public website storage key `sarhad-cms-articles` as Approved + Published when same browser/domain; drafts/review/rejected stay private.
PRODUCTION BACKEND REQUIRED: secure auth, protected routes, server-side permissions, secure sessions, database, safe uploads. Not faked in frontend. No passwords/API keys in code. No fake users/audience stats.
Acceptance: admin create/save, editor review, unapproved blocked, approve+publish, unauthorized role blocked, published sync, corrections/history, responsive.
