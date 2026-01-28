"""
Token counter for chat transcripts using tiktoken.
Usage:
    python token_counter.py --file chat.txt --model gpt-4
"""
import argparse
import sys
from pathlib import Path

try:
    import tiktoken
except Exception as e:
    print("ERROR: tiktoken not installed. Install with: pip install tiktoken")
    sys.exit(1)

def get_encoding_for_model(model_name: str):
    """
    Try to get a model-specific encoding, otherwise fall back to cl100k_base.
    """
    try:
        return tiktoken.encoding_for_model(model_name)
    except Exception:
        # fallback to a general encoding compatible with OpenAI Chat models
        try:
            return tiktoken.get_encoding("cl100k_base")
        except Exception as e:
            raise RuntimeError(
                f"Could not find an encoding for model '{model_name}' and fallback failed: {e}"
            )

def main():
    parser = argparse.ArgumentParser(description="Count tokens in a chat transcript using tiktoken.")
    parser.add_argument("--file", "-f", required=True, help="Path to chat transcript file (UTF-8).")
    parser.add_argument("--model", "-m", default="gpt-4", help="Model name (used to pick encoding).")
    parser.add_argument("--preview", "-p", action="store_true", help="Show first 64 tokens (for sanity check).")
    args = parser.parse_args()

    chat_file = Path(args.file)
    if not chat_file.exists():
        print(f"File not found: {chat_file}")
        sys.exit(1)

    text = chat_file.read_text(encoding="utf-8")

    try:
        encoding = get_encoding_for_model(args.model)
    except RuntimeError as e:
        print("Encoding error:", e)
        sys.exit(1)

    try:
        tokens = encoding.encode(text)
    except Exception as e:
        print("Error while encoding text to tokens:", e)
        sys.exit(1)

    print(f"Model: {args.model}")
    print(f"Total tokens: {len(tokens):,}")

    if args.preview:
        print()
        print("First 64 tokens (preview):")
        print(tokens[:64])
        # optional: show decoded preview to verify encoding roundtrip
        try:
            decoded_preview = encoding.decode(tokens[:64])
            print("\nDecoded preview (first 64 tokens):")
            print(decoded_preview)
        except Exception:
            # Not all encoders support decode; ignore if not available
            pass


if __name__ == "__main__":
    main()
