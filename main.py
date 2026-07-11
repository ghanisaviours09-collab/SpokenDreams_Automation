from Core.loader import Loader
from Core.manager import Manager

def main():
    print("=" * 60)
    print("SpokenDreams AI Automation System")
    print("Version 1.0")
    print("=" * 60)

    loader = Loader()
    loader.load()

    manager = Manager(loader)
    manager.start()

if __name__ == "__main__":
    main()