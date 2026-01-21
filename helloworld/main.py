"""Top-level implementation of the helloworld program."""

import argparse
import sys

import helloworld


parser = argparse.ArgumentParser(
        description='A simple example program to print a friendly greeting.')
parser.add_argument('--version', action='version',
        version='helloworld ' + helloworld.__version__)


# PUBLIC_INTERFACE
def hello_world() -> str:
    """Return the canonical greeting for the helloworld program."""
    return "Hello, world"


# PUBLIC_INTERFACE
def main(argv=None):
    """CLI entrypoint for the helloworld program.

    Parameters
    ----------
    argv:
        Optional argv list (including program name as argv[0]). If not provided,
        defaults to sys.argv.

    Returns
    -------
    int
        Process exit code (0 for success).
    """
    if argv is None:
        argv = sys.argv

    # The helloworld program doesn't expect any arguments.
    # This just checks for the special --version and --help arguments and
    # ensures the user hasn't passed any other unrecognized arguments.
    parser.parse_args(argv[1:])

    print(hello_world())

    return 0
