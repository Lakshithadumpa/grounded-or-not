
from document_loader import load_reference
from checker import check_answer


def main():
    print("\n=== GROUNDED OR NOT ===\n")

    file_path = input(
        "Enter reference document path (PDF/TXT): "
    ).strip().strip('"')

    try:
        reference = load_reference(file_path)

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"\nError: {error}")
        return

    print("\nReference document loaded successfully!")

    print("\nEnter the AI-generated answer.")
    print("Type END on a new line when finished:\n")

    answer_lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        answer_lines.append(line)

    answer = "\n".join(answer_lines)

    if not answer.strip():
        print("\nError: No answer provided.")
        return

    results = check_answer(reference, answer)

    print("\n=== CHECKING RESULTS ===\n")

    for result in results:
        print("Claim:", result["claim"])
        print("Verdict:", result["verdict"])
        print("-" * 40)


if __name__ == "__main__":
    main()
