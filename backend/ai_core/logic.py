import os
import json
from openai import OpenAI
from backend.schemas import (
    NarrativePotential,
    CharacterCoreDNA,
    NarrativeStructure,
    Pillar,
    WovenScene,
)

# Client is initialized within the function to allow for lazy instantiation
# and to prevent errors during test collection when API keys may not be set.

def run_genesis_forge(seed: str) -> NarrativePotential:
    """
    Explodes a Primal Seed into a cloud of narrative potential.
    """
    # Placeholder logic
    return NarrativePotential(
        core_conflict="Order vs. Chaos",
        central_questions=[
            f"What if {seed} led to a collapse of society?",
            "How does a hero rise from the ashes of this conflict?"
        ],
        potential_genres=["Dystopian", "Sci-Fi", "Thriller"]
    )


def forge_archetype(archetype: str) -> CharacterCoreDNA:
    """
    Forges the immutable psychological core for a chosen archetype using an AI model.
    """
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    system_prompt = """You are a master mythologist and Jungian psychologist. Your task is to define the immutable core of a character archetype. Respond ONLY with a valid JSON object containing three keys: "primal_desire", "foundational_fear", and "fatal_flaw". Do not include any other text, explanations, or markdown."""
    user_prompt = f"The archetype is: {archetype}"

    try:
        completion = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        response_content = completion.choices[0].message.content
        archetype_data = json.loads(response_content)

        return CharacterCoreDNA(
            primal_desire=archetype_data.get("primal_desire", "N/A"),
            foundational_fear=archetype_data.get("foundational_fear", "N/A"),
            fatal_flaw=archetype_data.get("fatal_flaw", "N/A")
        )
    except Exception as e:
        # In a real application, this would be logged extensively.
        print(f"Error calling OpenAI or parsing response: {e}")
        return CharacterCoreDNA(
            primal_desire="Error generating desire",
            foundational_fear="Error generating fear",
            fatal_flaw="Error generating flaw"
        )


def generate_loom_structure(blueprint: str) -> NarrativeStructure:
    """
    Presents the unbreakable pillars of a chosen narrative structure.
    """
    structures = {
        "3-Act Gorilla": NarrativeStructure(
            blueprint_name="3-Act Gorilla",
            pillars=[
                Pillar(name="Act 1: The Setup", description="Introduce the world and characters. The Inciting Incident disrupts the hero's ordinary world."),
                Pillar(name="Act 2: The Confrontation", description="The hero faces rising stakes and obstacles, culminating in a Midpoint Reversal."),
                Pillar(name="Act 3: The Resolution", description="The hero confronts the final antagonist, leading to the Climax and Final Apotheosis.")
            ]
        ),
        "6-Act Dragon": NarrativeStructure(
            blueprint_name="6-Act Dragon",
            pillars=[
                Pillar(name="Pillar 1: Setup", description="..."),
                Pillar(name="Pillar 2: Inciting Incident", description="..."),
                Pillar(name="Pillar 3: Rising Action", description="..."),
                Pillar(name="Pillar 4: Midpoint", description="..."),
                Pillar(name="Pillar 5: Falling Action", description="..."),
                Pillar(name="Pillar 6: Climax & Resolution", description="...")
            ]
        )
    }
    return structures.get(
        blueprint,
        NarrativeStructure(blueprint_name="Unknown", pillars=[])
    )

def weave_flesh(pillar_name: str, skeleton_context: dict) -> WovenScene:
    """
    Weaves the flesh of prose onto a single, specified pillar of the skeleton.
    """
    # Placeholder logic
    return WovenScene(
        text=f"This is the generated scene for the pillar: '{pillar_name}'. It is woven from the context provided: {skeleton_context}."
    )
