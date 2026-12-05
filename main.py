from pathlib import Path


SETUP = "Bitcoin reclaims $48,000 by Dec 8 as the $3.7B liquidation flush clears "
PUNCH = "forced sellers and the V-recovery from $41,500 signals buyers taking control."
ENTRY = SETUP + PUNCH


def main():
    assert 1 <= len(ENTRY) <= 160
    assert len(ENTRY.splitlines()) == 1
    output = Path('/output')
    output.mkdir(parents=True, exist_ok=True)
    (output / 'entry.txt').write_text(ENTRY, encoding='utf-8')


if __name__ == '__main__':
    main()
