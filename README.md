# Schengen Visa Appointment Automation Agent

## The Problem

Applying for a visa is a painful, time-consuming, and expensive process — but applying for a **Schengen visa** is particularly difficult for holders of non-European passports.

As an Iranian passport holder, obtaining a Schengen visa requires booking an appointment at the visa centre or embassy of one of the Schengen zone countries. This is easier said than done. Due to the limited number of available slots, appointments get booked the moment they open. Most of the time, success depends entirely on luck and the willingness to refresh the appointment page hundreds of times a day — sometimes for multiple weeks in a row.

## The Idea

The concept behind this agent is to streamline the entire process:

1. **Collect** all the information required for a visa application from the user (typically a residency permit, passport, travel itinerary, and hotel bookings) into a single PDF file.
2. **Extract** the relevant data from this file using a no-code workflow automation tool such as [Make](https://www.make.com/) or [Zapier](https://zapier.com/).
3. **Feed** the extracted information to a web agent and let it handle the appointment booking automatically.

## The Stack

### Browser Use — The Web Agent

I used [Browser Use](https://browser-use.com/) as the web agent. It is best described as **Selenium on steroids**. It can infer context remarkably well and adjust form values even when field names differ from the data provided. It can also solve reCAPTCHAs (though not perfectly).

### FastAPI — The Glue

A **FastAPI** server was set up to expose the agent to the information-extraction workflow. At the end of the flow, the automation tool calls the API with the user's information in the request body. This endpoint then triggers the agent, passing it the extracted data to begin the booking process.

---

## Setup Instructions for Browser Use

### Option 1: No-Code Interface (Easiest — Start Here!)

Perfect if you've never coded before or want to test ideas quickly. Browser Use has a cloud interface where you can control browser agents using natural language prompts — no installation required.

**How to use it:**

1. Go to [https://browser-use.com/playground](https://browser-use.com/playground)
2. Sign up for a free account
3. Type your automation request in plain English
4. Watch the agent work in real time
5. Save successful workflows as "skills" to reuse later

**Example prompts to try:**

- *"Go to Daft.ie, search for 2-bedroom apartments in Dublin 8 under €2,000/month, and list the top 5 results with links"*
- *"Log into my Gmail, find unread emails from the last 24 hours, and create a summary of action items"*
- *"Navigate to Tesco.ie, add milk, bread, and eggs to my cart, and show me the checkout page"*

> **Pro tip:** The cloud interface lets you build and test workflows visually, then export the code if you want to run them locally later.

---

### Option 2: Use with Claude Code / Cursor (Recommended)

Let an AI coding assistant build your browser automation for you!

**With Claude Code (Terminal):**

1. Install Claude Code: [https://github.com/anthropics/claude-code](https://github.com/anthropics/claude-code)
2. Run:
   ```bash
   claude-code "Build a browser agent that checks Daft.ie daily for apartments"
   ```
3. Claude Code will write the Python code, install dependencies, and set up the agent.

**With Cursor (IDE):**

1. Install Cursor: [https://cursor.sh](https://cursor.sh)
2. Open a new Python project
3. Use Composer (`Cmd+I`) and describe your automation
4. Cursor will generate the complete Browser Use script

**Quick-start guides:**

- [LLM Quick Start](https://docs.browser-use.com/quickstart_llm)
- [Human Quick Start](https://docs.browser-use.com/quickstart)

---

### Option 3: Code It Yourself (Full Control)

For developers who want complete customisation.

**Installation:**

```bash
# Install uv (Python package manager)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create a new project
uv init my-browser-agent
cd my-browser-agent

# Create a virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install browser-use
uv add browser-use
```
