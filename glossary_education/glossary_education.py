"""glossary_generator.py

AI glossary & education content generator.

Goal:
- Maintain a list of AI/ML terms.
- For each term, store:
  - Plain-language definition
  - Culturally grounded analogy
  - 30–45 second video outline

Later, you can replace the placeholder logic with LLM calls.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class TermExplainer:
    term: str
    definition: str
    analogy: str
    video_outline: str


def get_terms() -> List[TermExplainer]:
    """Return a few sample terms and explanations."""
    return [
        TermExplainer(
            term="Neural Network",
            definition="A type of machine learning model inspired by how the brain processes information.",
            analogy=(
                "Think of a big choir. Each singer (neuron) adds their voice, and together they create "
                "a powerful song. A neural network is like that choir learning a song through practice."
            ),
            video_outline=(
                "Hook: 'Imagine a choir learning a new song.'\n"
                "Body: Connect choir sections to layers in a neural network, each refining the sound.\n"
                "Close: 'That's how neural networks learn patterns from data.'"
            ),
        )
    ]


def main() -> None:
    terms = get_terms()
    print("=== AI GLOSSARY DRAFT ===\n")
    for t in terms:
        print(f"Term: {t.term}\nDefinition: {t.definition}\nAnalogy: {t.analogy}\n")
        print("Video Outline:\n" + t.video_outline)
        print("\n---\n")


if __name__ == "__main__":
    main()
