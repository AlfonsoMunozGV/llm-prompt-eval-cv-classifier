import json
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.runnables import RunnableLambda
from langchain_openai import ChatOpenAI

from evaluator import evaluate_model
from models.fake_model import FakeModel

# Rutas del proyecto
BASE_DIR = Path(__file__).parent
PROMPTS_DIR = BASE_DIR / "prompts"

load_dotenv()

def load_dataset():

    with open(BASE_DIR / "dataset.json", "r", encoding="utf-8") as file:
        dataset = json.load(file)

    return dataset

def load_prompts():

    prompts = {}

    for filename in ["prompt_v1.txt", "prompt_v2.txt"]:

        with open(PROMPTS_DIR / filename, "r", encoding="utf-8") as file:
            prompts[filename.replace(".txt", "")] = file.read()

    return prompts


def create_models(use_fake=False):

    if use_fake:
        fake_model = FakeModel()

        return {
            "fake": RunnableLambda(fake_model.invoke)
        }

    return {
        "fast": ChatOpenAI(
            model=os.getenv("FAST_MODEL", "fast"),
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL"),
            temperature=0.1
        ),

        "smart": ChatOpenAI(
            model=os.getenv("SMART_MODEL", "smart"),
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL"),
            temperature=0.1
        )
    }

def print_results(results):

    headers = [
        "Modelo",
        "Prompt",
        "Dataset",
        "Accuracy min",
        "Accuracy medio",
        "Accuracy max",
        "Latencia media",
        "Invalidas",
        "Umbral 75%"
    ]

    rows = []

    for result in results:

        threshold = (
            "SI" if result["avg_accuracy"] >= 75 else "NO"
        )

        rows.append([
            result["model"],
            result["prompt"],
            result["dataset"],
            f'{result["min_accuracy"]:.1f}%',
            f'{result["avg_accuracy"]:.1f}%',
            f'{result["max_accuracy"]:.1f}%',
            f'{result["avg_latency"]:.3f} s',
            result["invalid_outputs"],
            threshold
        ])

    widths = []

    for i, header in enumerate(headers):

        width = max(
            len(header),
            max(len(str(row[i])) for row in rows)
        )

        widths.append(width)

    separator = "+".join("-" * (width + 2) for width in widths)

    print("\n" + separator)

    print(
        "| " +
        " | ".join(
            header.ljust(widths[i])
            for i, header in enumerate(headers)
        ) +
        " |"
    )

    print(separator)

    for row in rows:

        print(
            "| " +
            " | ".join(
                str(value).ljust(widths[i])
                for i, value in enumerate(row)
            ) +
            " |"
        )

    print(separator)


def print_holdout_failures(results):

    print("\nERRORES EN EL HOLD-OUT")

    for result in results:

        if result["dataset"] != "holdout":
            continue

        print(
            f'\nModelo: {result["model"]} | '
            f'Prompt: {result["prompt"]}'
        )

        if len(result["failures"]) == 0:
            print("No se han producido errores.")
            continue

        for failure in result["failures"]:

            print(
                f'CV: {failure["id"]} | '
                f'Esperado: {failure["expected"]} | '
                f'Obtenido: {failure["predicted"]}'
            )


def main():

    import argparse

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--fake",
        action="store_true",
        help="Utilizar el modelo falso"
    )

    args = parser.parse_args()

    print("Cargando dataset...")
    dataset = load_dataset()

    print("Cargando prompts...")
    prompts = load_prompts()

    print("Inicializando modelos...")
    models = create_models(args.fake)

    datasets = {
        "dev": dataset["dev"],
        "holdout": dataset["holdout"]
    }

    results = []

    for model_name, model in models.items():

        for prompt_name, prompt_text in prompts.items():

            for dataset_name, cases in datasets.items():

                print(
                    f"\nEvaluando {model_name} | "
                    f"{prompt_name} | {dataset_name}"
                )

                metrics = evaluate_model(
                    model,
                    prompt_text,
                    cases,
                    runs=5
                )

                # Guardamos los resultados
                results.append({
                    "model": model_name,
                    "prompt": prompt_name,
                    "dataset": dataset_name,
                    **metrics
                })

    # Mostrar resultados
    print_results(results)

    print_holdout_failures(results)

    print("\nEvaluacion finalizada.")


if __name__ == "__main__":
    main()
