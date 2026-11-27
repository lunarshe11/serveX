import argparse
import webbrowser
from pathlib import Path

from . import __version__
from .server import create_server


def build_parser():
    parser = argparse.ArgumentParser(prog="servex", description="a fast and simple local http server", epilog="example: servex --port 8080 --directory ./public --open")
    parser.add_argument("-p", "--port", type=int, default=8000)
    parser.add_argument("-b", "--bind", default="127.0.0.1")
    parser.add_argument("-d", "--directory", default=".")
    parser.add_argument("--open", action="store_true", dest="open_browser")
    parser.add_argument("--cors", action="store_true")
    parser.add_argument("--no-listing", action="store_true")
    parser.add_argument("--no-cache", action="store_true")
    parser.add_argument("--header", action="append", default=[], metavar="NAME: VALUE")
    parser.add_argument("-q", "--quiet", action="store_true")
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("port must be between 0 and 65535")
    for header in args.header:
        if ":" not in header:
            parser.error("--header must use NAME: VALUE format")
        name, value = header.split(":", 1)
        if not name.strip() or "\r" in value or "\n" in value:
            parser.error("invalid header")
    try:
        server = create_server(args.bind, args.port, args.directory, headers=args.header, cors=args.cors, no_listing=args.no_listing, no_cache=args.no_cache)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    host, port = server.server_address[:2]
    display_host = "localhost" if host in ("0.0.0.0", "::") else host
    url = f"http://{display_host}:{port}"
    print(f"serveX {__version__}")
    print(f"serving {Path(args.directory).expanduser().resolve()}")
    print(f"local:   {url}")
    if host in ("0.0.0.0", "::"):
        print(f"network: listening on {host}:{port}")
    print("press ctrl+c to stop")
    if args.open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
