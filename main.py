from core.fastmcp import mcp
from Tools.google_classroom import *  # noqa


def main():
    print("Hello from stass!")
    mcp.run(transport="stdio", host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
