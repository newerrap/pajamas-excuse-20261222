import os

EXCUSE = "Real clothes require a bra and a personality, and I budgeted for neither today."


def main():
    os.makedirs('/output', exist_ok=True)
    path = '/output/entry.txt'
    with open(path, 'w') as f:
        f.write(EXCUSE + '\n')
    os.chmod(path, 0o644)


if __name__ == '__main__':
    main()
