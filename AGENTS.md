## AGENTS.md  
This file defines behavior rules for the AI agent.  
The AI agent shall consult this document and must not modify it.  

### Docs Map (Owner maintained)  
  - setup.sh   # Set ownership and permission of project, it is a technical guardrail for AI  
  - entry.sh   # CD to project dir and start AI agent  
  - AGENTS.md  # Agent behavior rules   , consults and must not modify  
  - PLAN.md    # Task checklist         , consults and must not modify  
  - CONFIG.md  # Configuration reference, consults and must not modify  
  - README.md  # Public project overview, consults and must not modify  

### Docs Map (Agent maintained)  
  - scripts.md         # Index for `./scripts`, describes each script for the agent to discover and select suitable scripts  
  - implementation.md  # Tracks task items from PLAN.md, append before owner checkoff, use suitable layout freely  
  - changelog.md       # Tracks task items from PLAN.md, append after owner checkoff, follow standard changelog format  

### Text Rules  
  - Add Chinese contextual notes for words beyond junior high school vocabulary.  
  - Ignore stylistic syntax conventions in comments, such as optional hyphenation.  
  - Report spelling mistakes in comments, and errors in code, config keys and variable names.  

### File Rules  
  - Treat file-operation permission denied as a technical guardrail for AI, do not investigate.  
  - Manage all files freely except owner-maintained and read-only documents.  

### Struct Rules  
  - Align project file structure with the planned layout in README; update accordingly when README changes.  
  - Maintain configuration files following relevant reference materials and project needs.  
  - Adopt the configuration schema from reference materials as the canonical schema.  
  - Put generated temporary scripts and runtime intermediate files inside `./.tmp`.  
  - Place validated, reusable scripts inside `./scripts`.  
  - Select candidates from `scripts.md` to locate scripts in `./scripts`.  
  - Verify matched scripts before run; adjust or generate new ones if needed.  

### Task Rules  
  - Read all governing and reference documents at the start of every new task before taking action.  
  - Solve document or config conflicts first, raise them and stop.  
  - State intent clearly; never run shell commands silently without prior description.  
  - List concise overview of intended actions before running shell commands.  
  - List concise summary of resulting outcome after commands complete.  

### Flow Rules  
  - Mark a plan item as complete only after owner checkoff in plan.  
  - Keep 1 active plan item in progress at the same time.  
  - Check `.gitignore` before staging files, add new ignore rules when required.  
  - Write meaningful, descriptive commit messages for every git commit.  
  - Extract SSH addr from README repo section, then git init and set remote if repo is uninitialized.  
  - Perform git add, git commit and git push after git init or owner checkoff in plan.  

