import os

title = "2 AM Crispy Rice Cloud"
pantry = ["leftover cooked rice", "shredded cheese", "chili crisp"]
method = [
    "Press the rice into a thin pancake in a hot dry skillet until the edges turn golden and crisp.",
    "Scatter cheese over the top, cover for one minute, then slide it onto a plate.",
    "Spoon chili crisp over everything, fold it like a taco, and eat it standing in the fridge light.",
]


def assemble_recipe():
    if len(pantry) != 3:
        raise ValueError("the snack must use exactly three ingredients")
    if not 2 <= len(method) <= 4:
        raise ValueError("the snack must have two to four steps")
    if "chili crisp" not in pantry[-1] or "fridge light" not in method[-1]:
        raise ValueError("chili crisp finishes it, eaten in the fridge light")
    lines = [title, "Ingredients:"]
    lines.extend(f"- {item}" for item in pantry)
    lines.append("Steps:")
    lines.extend(f"{n}. {step}" for n, step in enumerate(method, 1))
    return "\n".join(lines)


if __name__ == "__main__":
    recipe = assemble_recipe()
    if not 350 <= len(recipe) <= 600:
        raise ValueError("recipe must stay within 350-600 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as card:
        card.write(recipe)
    print(len(recipe))
