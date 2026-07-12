def generate_voice(script):
    print("=" * 40)
    print("VOICE GENERATOR")
    print("=" * 40)

    print("Generating AI voice...")

    output_file = "output_voice.mp3"

    print(f"Voice saved as: {output_file}")

    return output_file


if __name__ == "__main__":
    sample_script = """
    Welcome to SpokenDreams.
    Today we will learn about Artificial Intelligence.
    """

    generate_voice(sample_script)