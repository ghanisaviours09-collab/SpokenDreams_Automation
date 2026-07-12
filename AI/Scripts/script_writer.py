def generate_script(topic):
    print("=" * 40)
    print("SCRIPT WRITER")
    print("=" * 40)

    script = f"""
Title: {topic}

Welcome to today's video.

Today we are going to explore {topic} in a simple and engaging way.

If you enjoy AI generated educational videos,
please Like, Subscribe and Share.

Thank you for watching.
"""

    return script


if __name__ == "__main__":
    topic = "Artificial Intelligence"
    print(generate_script(topic))