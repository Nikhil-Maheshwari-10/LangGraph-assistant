import os
from app.state import AgentState
from litellm import completion
import litellm
from dotenv import load_dotenv

load_dotenv()

def validate_input(state: AgentState) -> AgentState:
    problem = state.get("problem", "").strip()
    if not problem:
        return {"errors": ["Input problem cannot be empty."]}

    refined = problem  
    return {"refined_problem": refined}

def reasoning_step(state: AgentState) -> AgentState:
    if state.get("errors"):
        return state
    
    problem = state["refined_problem"]

    try:
        response = completion(
            model="gemini/gemini-2.5-flash-lite", 
            messages=[
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant. "
                "Provide a concise, high-level reasoning summary outlining the main steps "
                "to solve the problem. Do not include detailed internal reasoning."
            )
        },
        {
            "role": "user",
            "content": f"Problem: {problem}\n\nProvide the reasoning steps to solve this."
        }
    ],
            api_key=os.getenv("GEMINI_API_KEY")
        )
        content = response.choices[0].message.content
        
        # Token usage
        if hasattr(response, "usage"):
            print(f"\n[Reasoning Step] Token Usage: {response.usage}")
            print(f"[Reasoning Step] Total Tokens: {response.usage.total_tokens}")

        steps = [line.strip() for line in content.split('\n') if line.strip()]
        return {"reasoning_steps": steps}
    except Exception as e:
        return {"errors": [str(e)]}

def finalize_output(state: AgentState) -> AgentState:
    if state.get("errors"):
        return state
    
    steps = state.get("reasoning_steps", [])
    problem = state.get("refined_problem")
    
    steps_text = "\n".join(steps)
    try:
        response = completion(
            model="gemini/gemini-2.5-flash-lite",
            messages=[
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant. "
                "Generate a clear, structured final answer based on the provided reasoning steps."
            )
        },
        {
            "role": "user",
            "content": f"Problem: {problem}\n\nReasoning Steps:\n{steps_text}\n\nFinal Answer:"
        }
    ],
            api_key=os.getenv("GEMINI_API_KEY")
        )
        final_answer = response.choices[0].message.content
        
        # Token usage
        if hasattr(response, "usage"):
             print(f"\n[Final Output] Token Usage: {response.usage}")
             print(f"[Final Output] Total Tokens: {response.usage.total_tokens}")
        return {"final_answer": final_answer}

    except Exception as e:
        return {"errors": [str(e)]}
