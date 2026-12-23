class ObjectTracker:

    def __init__(self):
        self.tracker = "bytetrack.yaml"

    def track(self, model, frame):
        results = model.track(
            frame,
            persist=True,
            tracker=self.tracker,
            verbose=False
        )
        return results