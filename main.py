from agents.orchestrator import Orchestrator


def main():
    orchestrator = Orchestrator()

    report_path = orchestrator.run()

    print(f"\nBrief saved as: {report_path}")


if __name__ == "__main__":
    main()