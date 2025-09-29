import argparse
from slide_generator import generate_slides

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--notes", required=True, help="Path to text notes")
    parser.add_argument("--output", required=True, help="Output PPTX file path")
    args = parser.parse_args()

    with open(args.notes, "r") as f:
        lines = f.readlines()

    prs = generate_slides(lines)
    prs.save(args.output)
    print(f"✅ Presentation saved at {args.output}")
