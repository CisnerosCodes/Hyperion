import sys
import os

# Add 'src' to python path so we can import modules easily
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.cortex.engine import HyperionEngine

def main():
    print("--- HYPERION NEURO-SYMBOLIC LAYER: ONLINE ---")
    
    # Initialize the Brain
    brain = HyperionEngine()
    
    # Interactive Loop
    while True:
        try:
            user_input = input("\n[HYPERION] > ")
            if user_input.lower() in ['exit', 'quit']:
                break
                
            # Simulate a Visual Context (In the real app, this comes from pygetwindow)
            # For now, we hardcode it or parse it from input like "vscode: run tests"
            if ":" in user_input:
                context, command = user_input.split(":", 1)
            else:
                context = "desktop" # Default context
                command = user_input
                
            context = context.strip()
            command = command.strip()
            
            # 1. PERCEIVE
            action, confidence = brain.perceive(context, command)
            
            print(f"   Context: [{context}]")
            print(f"   Command: '{command}'")
            print(f"   -> Perception: {action} ({confidence:.2f})")

            # Execute if we have a confident action
            if action not in ("UNKNOWN", "UNCERTAIN"):
                from src.motor.scripts import execute_action
                success = execute_action(action)
                if success:
                    print(f"   [✓] Action executed successfully")
                else:
                    print(f"   [✗] Action execution failed")
            
            # 2. ACTIVE LEARNING (If uncertain)
            if action == "UNKNOWN" or action == "UNCERTAIN":
                print("   [?] I am unsure. What should I do?")
                new_action = input("   [TEACH] Action Name: ").upper()
                if new_action:
                    brain.learn(context, command, new_action)
                    print("   [OK] Learned.")
            
            # 3. CORRECTION (Optional Override)
            # In a real GUI, this would be an "Undo/Edit" button
            
        except KeyboardInterrupt:
            break
            
    print("\n[HYPERION] Offline.")

if __name__ == "__main__":
    main()