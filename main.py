from agent.agent import run_agent
from rag.rag_pipeline import run_rag_generation


def main():

    print("\n🎬 Entertainment AI System\n")

    genre = input("Enter genre: ")
    date = input("Enter date: ")

    result = run_agent(genre, date)

    print("\n=== GENERATED TITLE ===")
    print(result["title"])

    print("\n=== PLAN ===")
    print(result["plan"])

    choice = input("\nGenerate scene? (yes/no): ")

    if choice.lower() == "yes":
        scene = run_rag_generation(result["title"])

        print("\n=== GENERATED SCENE ===\n")
        print(scene)


if __name__ == "__main__":
    main()