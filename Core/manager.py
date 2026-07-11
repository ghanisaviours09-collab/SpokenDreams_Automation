class Manager:
    def __init__(self, loader):
        self.loader = loader

    def start(self):
        print("[Manager] Starting AI Automation System...")
        print("[Manager] Loaded Config Files:", len(self.loader.configs))
        print("[Manager] System Ready.")