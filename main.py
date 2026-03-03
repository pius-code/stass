from core.fastmcp import mcp
from Tools.google_classroom import *  # noqa


def main():
    print("Hello from stass!")
    mcp.run(transport="http")


if __name__ == "__main__":
    main()
