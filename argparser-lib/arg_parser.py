import argparse

parse = argparse.ArgumentParser(description="CLI Command")

parse.add_argument("--name", "-n")

args = parse.parse_args()

print("hello", args.name)
