import sys

def main():
  # accepting command-line args
  args = sys.argv

  # checking the args
  if len(args) != 2:
    print(f'Usage: python ${args[0]} <username>')
    return

  print(args)


if __name__ == '__main__':
  main()
