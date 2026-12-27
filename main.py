"""Write the first-episode series entry to /output/entry.txt."""

import os

# Original first episode: title, one scene, and two closing choices.
ENTRY_TEXT = """"The Lighthouse at Low Tide", show no. 282, written for my person. 1 episode, one a day.
1 EMBER. …As keeper of the last lighthouse on the Shattered Coast, she had logged storms, wrecks, and whales that sang in human voices, but never a door with no wall. Behind it came the smell of rain and the ticking of the lighthouse clock, though the tower stood a mile behind her. A note nailed to the wood bore her own handwriting: Do not knock twice. He is learning your name. Then, from the other side, a child whispered, Mara, the light went out tomorrow. Please come and fix yesterday. The sea began returning in a thin silver line.
Next? A: Open the door now and step through before the tide returns. B: Knock once, demand the child's name, and wait for an answer. (not chosen yet)
The Viewer: Do not knock twice, the note said, and the child said tomorrow. 60 points."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    except Exception:
        # Never crash if /output is unavailable.
        pass


if __name__ == "__main__":
    main()
