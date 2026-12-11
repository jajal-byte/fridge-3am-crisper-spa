from pathlib import Path
import os


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_ASSET_SIZE = 1_048_576


def main():
    asset_path = Path(__file__).resolve().parent / "asset.png"
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    asset_bytes = asset_path.read_bytes()

    if not asset_bytes.startswith(PNG_SIGNATURE):
        raise ValueError(f"{asset_path} is not a PNG: invalid signature")
    if len(asset_bytes) > MAX_ASSET_SIZE:
        raise ValueError(
            f"{asset_path} is too large: {len(asset_bytes)} bytes "
            f"(maximum {MAX_ASSET_SIZE})"
        )
    if len(asset_bytes) < 24 or asset_bytes[12:16] != b"IHDR":
        raise ValueError(f"{asset_path} is not a valid PNG: missing IHDR header")

    width = int.from_bytes(asset_bytes[16:20], "big")
    height = int.from_bytes(asset_bytes[20:24], "big")
    if width > 1024 or height > 1024:
        raise ValueError(
            f"{asset_path} dimensions {width}x{height} exceed the 1024x1024 limit"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(asset_bytes)


if __name__ == "__main__":
    main()
