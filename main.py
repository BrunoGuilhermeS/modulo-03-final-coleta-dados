from src.collectors.registry import (
    CMED_COLLECTORS,
    ANVISA_COLLECTORS,
)


def run_collectors(nome, collectors):
    print(f"\n{'=' * 60}")
    print(f"COLETA - {nome}")
    print(f"{'=' * 60}")

    for collector in collectors:
        try:
            print(f"→ {collector.__class__.__name__}")
            collector.download()
            print("   ✔ Concluído")
        except Exception as e:
            print(f"   ❌ Erro: {e}")


def main():
    run_collectors("CMED", CMED_COLLECTORS)
    run_collectors("ANVISA", ANVISA_COLLECTORS)


if __name__ == "__main__":
    main()