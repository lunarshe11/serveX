# serveX

a lightweight local http server with a clean cli. built with python and the standard library.

## features

- serve any local directory
- configurable host and port
- threaded requests
- open the server in your browser
- optional cors headers
- custom response headers
- disable directory listings
- disable browser caching
- no external dependencies

## requirements

- python 3.9+

## run

```bash
python -m servex
```

serve a specific folder:

```bash
python -m servex --directory ./public --port 8080
```

## options

| option | description |
| --- | --- |
| `-p, --port` | port to listen on. default: 8000 |
| `-b, --bind` | address to bind to. default: 127.0.0.1 |
| `-d, --directory` | directory to serve. default: current directory |
| `--open` | open the local address in your browser |
| `--cors` | enable permissive cors headers |
| `--no-listing` | disable directory listings |
| `--no-cache` | disable browser caching |
| `--header` | add a response header. can be repeated |
| `-q, --quiet` | reserved for future request log control |
| `-v, --version` | show version |

## examples

```bash
python -m servex --port 3000 --open
python -m servex -b 0.0.0.0 -p 8080 -d ./site
python -m servex --cors --no-cache
python -m servex --header "X-Powered-By: serveX"
python -m servex --no-listing
```

## install

```bash
pip install .
servex --help
```

## security

by default serveX listens only on 127.0.0.1. binding to 0.0.0.0 makes the server reachable from other devices on your network. only serve folders whose contents you are comfortable sharing. cors allows requests from any origin and should only be enabled when needed.

## license

mit
