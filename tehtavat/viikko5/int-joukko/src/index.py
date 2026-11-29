"""int-joukko"""

from int_joukko import IntJoukko
# for commit

def main():
    """for commit"""
    joukko = IntJoukko()

    joukko.lisaa(1)
    joukko.lisaa(2)
    joukko.lisaa(3)
    joukko.lisaa(2)

    print(joukko.to_int_list())


if __name__ == "__main__":
    main()
