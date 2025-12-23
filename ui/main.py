import streamlit as st
import sys
import os

# Ensure app module is visible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.graph import create_graph

st.set_page_config(page_title="AI Reasoning Assistant", layout="wide")

st.title("🤖 LangGraph AI Assistant")
st.markdown("Enter a problem below, and the AI will break it down into reasoning steps and provide a structured solution.")

problem = st.text_area("Problem Statement:", placeholder="e.g., How do I implement a binary search tree in Python?", height=150)

if st.button("Solve Problem", type="primary"):
    if not problem.strip():
        st.warning("Please enter a valid problem statement.")
    else:
        app = create_graph()
        
        # Container for results
        results_container = st.container()
        
        with st.status("Initializing Agent...", expanded=True) as status:
            try:
                inputs = {"problem": problem}
                
                # Create containers for sections
                reasoning_expander = st.expander("Reasoning Process", expanded=True)
                final_answer_expander = st.expander("Final Response", expanded=True)
                
                # Stream the graph execution
                final_answer = None
                errors = []
                
                for output in app.stream(inputs):
                    for node_name, state_update in output.items():
                        
                        if node_name == "input":
                            status.update(label="Query processing ...", state="running")
                            
                        elif node_name == "reasoning":
                            status.update(label="🧠 Reasoning...", state="running")
                            steps = state_update.get("reasoning_steps", [])
                            with reasoning_expander:
                                for i, step in enumerate(steps):
                                    st.write(f"**{i+1}.** {step}")
                                
                        elif node_name == "output":
                            status.update(label="🎉 Done!", state="complete")
                            final_answer = state_update.get("final_answer")
                            errors = state_update.get("errors", [])
                
                if errors:
                    st.error(f"Errors occurred: {errors}")
            
                if final_answer:
                    with final_answer_expander:
                        st.markdown(final_answer)
                    
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")
