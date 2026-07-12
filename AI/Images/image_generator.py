"""
SpokenDreams AI - Image Generator
Version 1.0
"""

def generate_images(topic):
    print("=" * 35)
    print("IMAGE GENERATOR")
    print("=" * 35)

    print(f"Generating image prompts for: {topic}")
    print()

    prompts = [
        f"Cinematic scene about {topic}, ultra realistic, 8K, dramatic lighting",
        f"Educational illustration of {topic}, clean background, high detail",
        f"Modern digital art of {topic}, vibrant colors, professional quality",
        f"Close-up concept of {topic}, realistic, sharp focus",
        f"Wide angle scene representing {topic}, cinematic composition"
    ]

    print("Generated Image Prompts:\n")

    for i, prompt in enumerate(prompts, start=1):
        print(f"{i}. {prompt}")

    return prompts


if __name__ == "__main__":
    generate_images("Artificial Intelligence")