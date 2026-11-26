
import time

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate

from schemas import CVDecision


def evaluate_model(model, prompt_text, cases, runs):

    parser = PydanticOutputParser( #interpreta y valida las respuestas
        pydantic_object=CVDecision
    )
    
    #{format_instructions} es un hueco dentro del prompt. get_format_instructions()
    # genera el contenido que colocamos en ese hueco, utilizando nuestro esquema de Pydantic.
    # Así conseguimos que el modelo sepa cómo debe responder y después podemos validar su respuesta con parser.parse().
    
    prompt = PromptTemplate.from_template(prompt_text) #convierte TXT a una plantilla de LangChain

    prompt = prompt.partial(
        format_instructions=parser.get_format_instructions()
    )

    chain = prompt | model

    accuracies = []
    latencies = []
    invalid_outputs = 0
    failures = []

    # Repetimos la evaluación las veces que indique runs
    for run in range(runs):

        correct = 0
        total_latency = 0

        for case in cases:

            start = time.perf_counter()

            try:
                # Enviamos el CV al modelo
                response = chain.invoke({
                    "cv": case["cv"]
                })

                # Validamos la respuesta con Pydantic
                result = parser.parse(response.content)

                # Comparamos con la respuesta esperada
                try:
                    assert result.decision == case["expected"]
                    correct += 1

                except AssertionError:
                    failures.append({
                        "id": case["id"],
                        "expected": case["expected"],
                        "predicted": result.decision
                    })

            except Exception as error:

                invalid_outputs += 1

                print(f"\nERROR en el CV {case['id']}:")
                print(f"Tipo de error: {type(error).__name__}")
                print(f"Descripción: {error}")

                if "response" in locals():
                    print(f"Respuesta del modelo: {response.content}")

                failures.append({
                    "id": case["id"],
                    "expected": case["expected"],
                    "predicted": "INVALIDA"
                })

            finally:
                total_latency += time.perf_counter() - start

        # Accuracy de esta repetición
        accuracy = (correct / len(cases)) * 100
        accuracies.append(accuracy)

        # Latencia media de esta repetición
        average_latency = total_latency / len(cases)
        latencies.append(average_latency)

    # Calculamos las métricas finales
    return {
        "min_accuracy": min(accuracies),
        "avg_accuracy": sum(accuracies) / len(accuracies),
        "max_accuracy": max(accuracies),
        "avg_latency": sum(latencies) / len(latencies),
        "invalid_outputs": invalid_outputs,
        "failures": failures
    }
