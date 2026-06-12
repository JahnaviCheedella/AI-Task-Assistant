# AI Task Assistant

A premium, interactive AI-powered assistant dashboard. The application utilizes a FastAPI backend powered by a Gemini 2.5 agent capable of managing user tasks, looking up local weather, and performing calculations. The frontend is a modern React application featuring a glassmorphic dark-themed layout, real-time sidebar task management, dynamically rendered widgets, and tool execution status logs.

---

## Architecture Overview

```mermaid
graph TD
    User([User Interface]) -->|User Query| ReactApp[React Frontend]
    ReactApp -->|POST /chat| FastAPI[FastAPI Backend]
    FastAPI -->|run_agent| GeminiAgent[Gemini 2.5 Agent]
    GeminiAgent -->|Parse & Clean JSON| ToolRouter{Tool router}
    
    ToolRouter -->|create_task| TasksDB[(Tasks Database)]
    ToolRouter -->|get_weather| WeatherAPI[Weather lookup]
    ToolRouter -->|calculate| Calc[Math evaluation]
    
    ReactApp -->|GET /tasks| FastAPI
    ReactApp -->|DELETE /tasks/:idx| FastAPI
    ReactApp -->|POST /tasks/clear| FastAPI
```

---

## Key Features

- **Interactive Gemini 2.5 Agent**: Sends natural language queries to an LLM agent that dynamically decides which tool to call.
- **Robust JSON Tool Parsing**: Resilient response handling sanitizes markdown fences (e.g. ` ```json ` blocks) returned by the Gemini API before parsing.
- **Full Tasks Dashboard**:
  - Live task sidebar updating automatically after chat-based creations or manual changes.
  - Interactive checklists to mark tasks as completed (removes them from the backend database).
  - One-click **Clear All** controls.
- **Dynamic Weather Widgets**: Displays local weather statistics inside a sleek widget whenever weather data is requested in the chat stream. Clears automatically when a subsequent non-weather question is asked.
- **Inline Calculator Helper**: Displays tool status badges for math equations evaluated by the backend.
- **Zero-State Suggestion Chips**: Quick-click cards to speed up interactions ("Create task Learn MCP", "Show my tasks", etc.).
- **High-Fidelity UI/UX**: Dark-theme aesthetics utilizing glassmorphism, Inter typography, micro-interactions, responsive flex layouts, and custom scrollbars.

---

## Project Structure

```text
ai-task-assistant/
├── backend/
│   ├── .env                 # Gemini API Key configuration
│   ├── agent.py             # Agent initialization and sanitization logic
│   ├── main.py              # FastAPI server endpoints
│   ├── requirements.txt     # Python requirements
│   └── tools.py             # Backend tool functions (tasks, weather, math)
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.js           # Dashboard UI and chat/widget state
│   │   ├── index.css        # Glassmorphic dark design system styles
│   │   └── index.js         # React DOM bootstrapper
│   └── package.json
└── README.md                # Project documentation
```

---

## Setup & Installation

### Backend Setup

1. **Navigate to the backend folder**:
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the Environment Variables**:
   Create a `.env` file in the `backend/` directory with your Gemini API Key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

5. **Start the FastAPI Dev Server**:
   ```bash
   uvicorn main:app --reload
   ```
   The backend will run on `http://localhost:8000`.

### Frontend Setup

1. **Navigate to the frontend folder**:
   ```bash
   cd ../frontend
   ```

2. **Install node modules**:
   ```bash
   npm install
   ```

3. **Start the React dev server**:
   ```bash
   npm start
   ```
   The frontend will open on `http://localhost:3000` (or `http://localhost:3001` if port 3000 is occupied).

---

## Usage Guide

- **Creating Tasks**: Type *"Create task Learn MCP"* or click the chip to add a task.
- **Checking Weather**: Type *"What's the weather in Seattle?"*. A custom weather card will appear on the sidebar.
- **Executing Math**: Type *"Calculate 128 * 45"*. The result is computed and shown instantly.
- **Clearing / Deleting Tasks**: Use the checkboxes in the sidebar to complete individual tasks, or click the **Clear All** button to delete all items.
