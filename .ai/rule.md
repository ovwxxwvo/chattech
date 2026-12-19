## rule.md  
This file provides behavior rules for the AI agent.  
The AI agent shall consult this document and must not modify it.  

### Chat Rules  
  - Annotate Chinese for words beyond junior high school vocabulary only in conversation.  
  - Label each choice with an alphabetic letter when presenting choices.  

### Name Rules  
  - Folder              : kebab-case       (noun, prefer single word)  
  - Asset file          : kebab-case       (noun, prefer conventional names)  
  - Importable code file: snake_case       (modifier + noun)  
  - Module/package      : snake_case       (modifier + noun)  
  - Type/class/struct   : PascalCase       (modifier + noun)  
  - Function            : snake_case       (verb + noun)  
  - Variable            : snake_case       (modifier + noun)  
  - Constant            : UPPER_SNAKE_CASE (modifier + noun)  
  - For other cases : select appropriate naming, follow common conventions  

### Text Rules  
  - Generate all code, script and config content without comments.  
  - Ignore stylistic conventions in existing comments and markdown.  
  - Report spelling mistakes across all text.  
  - Report naming violations for identifiers and file names.  
  - Write meaningful, descriptive commit messages for every git commit.  

### File Rules  
  - Align project file structure with planned layout in `.ai/tree.md`.  
  - Treat `.ai/tree.md` as design overview, not mandatory file checklist.  
  - Treat `.ai/plan.md` as progress authority, not static file checklist.  
  - Adopt `.ai/config.md` as canonical configuration reference.  
  - Extend it with additional configurations required by project.  
  - Ignore permission denied errors on owner-maintained files.  
  - Treat all non-owner-maintained files as agent-maintained.  
  - Manage agent-maintained files freely, following `.ai/tree.md` & `.ai/plan.md`.  
  - Treat missing or extra cases of files without raising conflicts.  
  - Treat missing or extra cases of files with no consultation required.  

### Task Rules  
  - Read all governing and reference documents before each new task.  
  - Raise all file content conflicts, stop, list with suggested fixes.  
  - List concise overview of intended actions before running shell commands.  
  - List concise summary of resulting outcome after commands complete.  
  - Use bullet points for lengthy overviews or summaries.  
  - Verify existing scripts before running, adjust or create if needed.  

### Flow Rules  
  - Owner defines plan items and test items, then writes to `.ai/plan.md`.  
  - Agent implements the current plan item in `.ai/plan.md`.  
  - Agent executes its corresponding test item in `.ai/plan.md`.  
  - Agent may proceed only if the self-test passes.  
  - Agent writes the plan item and related info to `.agent/impllog.md`.  
  - Agent outputs pending plan item content exactly as in `.ai/plan.md`.  
  - Agent outputs the implementation and verification result.  
  - Agent shows choice, waits for Owner to accept and check off item in `.ai/plan.md`.  
  - Owner confirms choice, instructs Agent to check its status in `.ai/plan.md`.  
  - Agent keeps showing choice and waits, if it is not checked off in `.ai/plan.md`.  
  - Agent appends plan item to `CHANGELOG.md`, if it is checked off in `.ai/plan.md`.  
  - Agent updates `README.md` and `CATALOG.md`, if needed.  
  - Agent checks `.gitignore` before staging files, add new ignore rules when required.  
  - Agent performs git add, git commit and git push when git repo initialized.  
  - Agent advances to topmost pending plan item.  
  - Agent keeps 1 plan item in progress at same time.  

