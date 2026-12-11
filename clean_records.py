import argparse
import re
import pandas as pd


def normalize_text(value: str) -> str:
    if not isinstance(value, str):
        return ""
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9\s]", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def clean_records(input_path: str, output_path: str) -> None:
    df = pd.read_csv(input_path)

    title_col = next((c for c in df.columns if c.lower() in {"title", "article_title", "ti"}), None)
    doi_col = next((c for c in df.columns if c.lower() in {"doi", "di"}), None)

    if title_col:
        df["_norm_title"] = df[title_col].apply(normalize_text)
    if doi_col:
        df["_norm_doi"] = df[doi_col].astype(str).str.lower().str.strip()

    if doi_col and title_col:
        df["is_duplicate"] = df.duplicated(subset=["_norm_doi"], keep="first") | df.duplicated(
            subset=["_norm_title"], keep="first"
        )
    elif title_col:
        df["is_duplicate"] = df.duplicated(subset=["_norm_title"], keep="first")
    elif doi_col:
        df["is_duplicate"] = df.duplicated(subset=["_norm_doi"], keep="first")
    else:
        df["is_duplicate"] = df.duplicated(keep="first")

    cleaned_df = df[~df["is_duplicate"]].drop(
        columns=[c for c in ["_norm_title", "_norm_doi", "is_duplicate"] if c in df.columns]
    )
    cleaned_df.to_csv(output_path, index=False)
    print(f"Saved {len(cleaned_df)} unique records to {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalize and deduplicate literature CSV exports.")
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--output", required=True, help="Path to output cleaned CSV file")
    args = parser.parse_args()
    clean_records(args.input, args.output)


if __name__ == "__main__":
    main()
