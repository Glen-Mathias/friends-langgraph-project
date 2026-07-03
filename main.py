# Add parent directory to path so we can import langsmith_config
import sys
from pathlib import Path
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent.parent))

# Load environment variables from .env file if it exists
env_path = Path(__file__).parent.parent / ".env"
if env_path.exists():
    load_dotenv(env_path)

import langsmith_config  # noqa: F401 - Loads LangSmith config
from graph.graph import create_graph
from schemas.state import AppState

def main():
    """Run the graph directly from CLI"""
    graph_app = create_graph()
    
    initial_state = AppState()
    config = {"configurable": {"thread_id": "cli-1"}}
    
    print("Starting Friends Multi-Agent System...")
    print("=" * 50)
    
    final_state_obj = initial_state
    for state in graph_app.stream(initial_state, config):
        # Accumulate state from each node
        for node_name, node_state in state.items():
            if node_state:
                print(f"\n[{node_name}]")
                if hasattr(node_state, 'joey') and node_state.joey:
                    print(f"  Joey: {node_state.joey.suggestion} ({node_state.joey.joey_mood})")
                if hasattr(node_state, 'monica') and node_state.monica:
                    print(f"  Monica: {node_state.monica.status} - {node_state.monica.reason}")
                if hasattr(node_state, 'chandler') and node_state.chandler:
                    print(f"  Chandler: {node_state.chandler.chandler_comment}")
                print(f"  Loop Count: {node_state.loop_count}, Done: {node_state.done}")
                final_state_obj = node_state
    
    print("\n" + "=" * 50)
    print("Final State:")
    print(f"Joey: {final_state_obj.joey}")
    print(f"Monica: {final_state_obj.monica}")
    print(f"Chandler: {final_state_obj.chandler}")
    print(f"Loop Count: {final_state_obj.loop_count}")
    print(f"Done: {final_state_obj.done}")

if __name__ == "__main__":
    main()

