import sys

class Canvas:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        # Simulating raw pixel buffer allocation
        self.buffer = bytearray(width * height * 4)

    def dispose(self):
        # Freeing memory explicitly to prevent OOM crashes
        self.buffer = None
        print("[Memory] Canvas buffer released successfully.")


def simulate_screenshot_stitching(scroll_steps, fail_on_leak=True):
    """
    Simulates a screenshot stitcher collecting overlapping frames.
    Demonstrates how unbounded canvas growth or missing cleanup causes crashes.
    """
    print(f"--- Starting Stitching Job ({scroll_steps} steps) ---")
    accumulated_height = 0
    step_height = 800
    canvases = []

    try:
        for i in range(scroll_steps):
            print(f"Capturing frame {i+1}/{scroll_steps}...")
            
            # Simulate edge case: infinite scroll trap or dynamic DOM mutation
            if i > 10 and fail_on_leak:
                raise MemoryError("DOM mutation loop detected: Unbounded height expansion!")

            canvas = Canvas(1200, step_height)
            canvases.append(canvas)
            accumulated_height += step_height

        print(f"Stitching completed! Total height: {accumulated_height}px")

    except MemoryError as e:
        print(f"[CRASH] Tool crashed due to edge case: {e}")
        print("[Recovery] Initiating emergency resource cleanup...")
        
    finally:
        # Ensuring garbage collection / cleanup runs to prevent leaks
        for c in canvases:
            c.dispose()
        canvases.clear()
        print("--- Job Finished ---\n")


if __name__ == "__main__":
    print("Scenario 1: Normal page (Safe execution)")
    simulate_screenshot_stitching(5, fail_on_leak=False)

    print("Scenario 2: Infinite-scroll or heavy dynamic page (Edge case crash)")
    simulate_screenshot_stitching(15, fail_on_leak=True)
