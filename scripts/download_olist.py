from pathlib import Path
import kagglehub


def main():
    root = Path(__file__).resolve().parents[1]
    output_dir = root / "data" / "raw" / "olist"

    output_dir.mkdir(parents=True, exist_ok=True)

    path = kagglehub.dataset_download(
        "olistbr/brazilian-ecommerce/versions/2",
        output_dir=str(output_dir)
    )


    print("Dataset downloaded:", path)




if __name__ == "__main__":
    main()