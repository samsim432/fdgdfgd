from apex.tools.light import LightTool


def main() -> None:
    tool = LightTool()

    result = tool.execute(
        action="on",
        device="bedroom light",
    )

    print("Success:", result.success)
    print("Message:", result.message)


if __name__ == "__main__":
    main()