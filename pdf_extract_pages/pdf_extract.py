import os
import yaml
from PyPDF2 import PdfReader, PdfWriter


def load_config(config_path="config.yaml"):
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    config.setdefault("suffix", "output")

    required = ["input_dir", "output_dir", "pages"]

    for key in required:
        if key not in config:
            raise ValueError(f"Falta parámetro obligatorio en config: {key}")

    return config


def parse_page_ranges(ranges_str):
    pages = set()

    for part in ranges_str.split(","):
        part = part.strip()

        if "-" in part:
            start, end = part.split("-")
            start = int(start)
            end = int(end)

            for p in range(start, end + 1):
                pages.add(p - 1)

        else:
            pages.add(int(part) - 1)

    return sorted(pages)


def process_pdfs(input_dir, output_dir, page_ranges, suffix):

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    pages = parse_page_ranges(page_ranges)

    for file_name in os.listdir(input_dir):
        if not file_name.lower().endswith(".pdf"):
            continue

        input_path = os.path.join(input_dir, file_name)

        try:
            reader = PdfReader(input_path)
            writer = PdfWriter()

            total_pages = len(reader.pages)
            contador = 0
            for p in pages:
                if p < total_pages:
                    writer.add_page(reader.pages[p])
                    contador += 1
                    print("pagina agregada: ", p+1)

            base_name = os.path.splitext(file_name)[0]
            output_name = f"{base_name}_{suffix}.pdf"
            output_path = os.path.join(output_dir, output_name)

            with open(output_path, "wb") as f:
                writer.write(f)

            print(f"Procesado: {file_name} → {output_path}")

        except Exception as e:
            print(f"Error procesando {file_name}: {e}")


def main():
    config = load_config()

    print("inicio el proceso")
    process_pdfs(
        config["input_dir"],
        config["output_dir"],
        config["pages"],
        config["suffix"]
    )
    print("fin de proceso ")

if __name__ == "__main__":
    main()
