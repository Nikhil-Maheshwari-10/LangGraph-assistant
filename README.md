# LangGraph AI Assistant

An agentic AI workflow built with LangGraph, LiteLLM, and Streamlit. This assistant takes a user problem, breaks it down into reasoning steps, and provides a structured solution.

## Features
- **LangGraph Workflow**: Structured 3-step pipeline (Input -> Reasoning -> Output).
- **LiteLLM integration**: Compatible with 100+ LLMs (configured for Gemini).
- **Streamlit UI**: Real-time visualization of the reasoning process.
- **Poetry**: Modern dependency management.

## Setup

1. **Clone the repository** 
   ```bash
   git clone https://github.com/Nikhil-Maheshwari-10/Langgraph-assistant.git
   ```
2. **Install dependencies**:
   ```bash
   poetry install
   ```

3. **Configure Environment**:
   - Rename `.env.example` to `.env`.
   - Add your Gemini API Key:
     ```env
     GEMINI_API_KEY=your_key_here
     ```

## Usage

Run the Streamlit application:

```bash
poetry shell
cd ui
streamlit run main.py
```

## Structure
- `app/graph.py`: Main LangGraph definition.
- `app/nodes.py`: Node logic (Validation, Reasoning, Formatting).
- `app/state.py`: State schema.
- `ui/main.py`: Frontend interface.
