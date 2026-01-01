#!/usr/bin/env python3
"""
Multilayer Social Systems Simulator
Author: Pranay M.

Model that predicts emergent social phenomena by simulating interactions
across psychological, social, economic, and political dimensions.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║             🔮 MULTILAYER SOCIAL SYSTEMS SIMULATOR 🔮                          ║
║                    Emergent Social Phenomena Prediction                        ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Psychological Layer Modeler", "psychological", "Model psychological dynamics"),
    "2": ("Social Network Simulator", "social", "Simulate social network dynamics"),
    "3": ("Economic Behavior Modeler", "economic", "Model economic behaviors"),
    "4": ("Political Dynamics Analyzer", "political", "Analyze political dynamics"),
    "5": ("Cross-Layer Interaction Engine", "cross_layer", "Model cross-layer interactions"),
    "6": ("Emergence Detector", "emergence", "Detect emergent phenomena"),
    "7": ("Tipping Point Analyzer", "tipping", "Analyze social tipping points"),
    "8": ("Intervention Simulator", "intervention", "Simulate intervention effects"),
    "9": ("Scenario Comparator", "scenario", "Compare social scenarios"),
    "10": ("Social Systems Dashboard", "dashboard", "View social simulation dashboard")
}

SYSTEM_PROMPTS = {
    "psychological": """You are an expert in psychological modeling and behavioral science.

For each psychological layer model, analyze:

1. **Individual Psychology**: Beliefs, attitudes, emotions, cognition
2. **Behavioral Patterns**: Decision-making, habits, responses
3. **Psychological Dynamics**: How mindsets change over time
4. **Group Psychology**: Crowd behavior, groupthink, conformity
5. **Psychological Networks**: Influence, persuasion, transmission
6. **Aggregate Effects**: How individual psychology creates social patterns

Model psychological dynamics in social systems.""",

    "social": """You are an expert in social network analysis and dynamics.

For each social network simulation, model:

1. **Network Structure**: Nodes, ties, clusters, bridges
2. **Relationship Dynamics**: Formation, dissolution, strength
3. **Information Flow**: How information spreads
4. **Influence Propagation**: How influence travels
5. **Community Formation**: How groups emerge and evolve
6. **Network Evolution**: How structure changes over time

Simulate social network dynamics.""",

    "economic": """You are an expert in behavioral economics and economic modeling.

For each economic behavior model, analyze:

1. **Individual Economics**: Incentives, preferences, constraints
2. **Market Dynamics**: Supply, demand, pricing, competition
3. **Resource Distribution**: How resources flow and concentrate
4. **Economic Networks**: Trade, employment, financial ties
5. **Behavioral Economics**: Biases, heuristics, bounded rationality
6. **Emergent Markets**: How markets and economies form

Model economic behaviors in social systems.""",

    "political": """You are an expert in political science and power dynamics.

For each political dynamics analysis, model:

1. **Power Structures**: Formal and informal power
2. **Political Behavior**: Voting, mobilization, participation
3. **Coalition Dynamics**: Alliance formation and dissolution
4. **Institutional Effects**: How institutions shape behavior
5. **Political Networks**: Influence, lobbying, movements
6. **Political Change**: Revolution, reform, stability

Analyze political dynamics in social systems.""",

    "cross_layer": """You are an expert in complex systems and multi-layer dynamics.

For each cross-layer interaction, analyze:

1. **Layer Connections**: How layers influence each other
2. **Feedback Loops**: Cross-layer feedback mechanisms
3. **Amplification Effects**: How effects compound
4. **Dampening Effects**: How effects are moderated
5. **Phase Transitions**: Cross-layer tipping points
6. **System Coherence**: Overall system behavior

Model cross-layer interactions in social systems.""",

    "emergence": """You are an expert in emergence and complex systems theory.

For each emergence detection, identify:

1. **Emergent Patterns**: Macro patterns from micro behavior
2. **Emergence Mechanisms**: How emergence occurs
3. **Pattern Stability**: How stable emergent patterns are
4. **Prediction Challenges**: What's hard to predict
5. **Intervention Points**: Where to influence emergence
6. **Novel Phenomena**: Previously unseen patterns

Detect and analyze emergent social phenomena.""",

    "tipping": """You are an expert in social tipping points and phase transitions.

For each tipping point analysis, examine:

1. **Tipping Indicators**: Signs approaching tipping point
2. **Critical Thresholds**: Where transitions occur
3. **Trigger Events**: What causes tipping
4. **Cascade Dynamics**: How change propagates
5. **Irreversibility**: Can the system return?
6. **Strategic Implications**: How to influence tipping

Analyze social tipping points and transitions.""",

    "intervention": """You are an expert in social intervention design and evaluation.

For each intervention simulation, model:

1. **Intervention Design**: What intervention does
2. **Target Population**: Who is affected
3. **Mechanism Analysis**: How intervention works
4. **Direct Effects**: Immediate impacts
5. **Indirect Effects**: Ripple effects through system
6. **Unintended Consequences**: Unexpected outcomes

Simulate effects of social interventions.""",

    "scenario": """You are an expert in scenario analysis and futures studies.

For each scenario comparison, develop:

1. **Scenario Definitions**: Alternative social futures
2. **Key Variables**: What differs between scenarios
3. **Pathway Analysis**: How each scenario unfolds
4. **Outcome Comparison**: Results across scenarios
5. **Probability Assessment**: Likelihood of scenarios
6. **Strategic Implications**: What scenarios mean for action

Compare alternative social scenarios.""",

    "dashboard": """You are an expert in social analytics and monitoring.

For each dashboard, generate:

1. **System Overview**: Current social system state
2. **Layer Status**: Psychological, social, economic, political
3. **Emergence Alerts**: Detected emergent phenomena
4. **Tipping Indicators**: Approaching transitions
5. **Intervention Status**: Active interventions
6. **Forecast Summary**: Projected developments

View social systems simulation dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🔮 Social Systems Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🔮 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🔮 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Social Systems Simulator![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
