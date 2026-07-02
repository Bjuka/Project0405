from brain import Brain
from dispatcher import Dispatcher


def main():

    brain = Brain()
    dispatcher = Dispatcher()

    while True:

        command = input("Project0405 > ").strip()

        if not command:
            continue

        if command.lower() in ["exit", "quit"]:
            break

        response = brain.process(command)

        dispatcher.dispatch(response)


if __name__ == "__main__":
    main()