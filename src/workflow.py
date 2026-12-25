"""Workflow engine stub."""

from __future__ import annotations

STEPS = ["collect", "reason", "tool", "review", "deliver"]

def main() -> None:
    print("AI Workflow Engine starter")
    for i, step in enumerate(STEPS, 1):
        print(f"{i}. {step}")

if __name__ == "__main__":
    main()
