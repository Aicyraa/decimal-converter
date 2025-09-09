

class Converters:

    @staticmethod
    def binary(number: int):
        binary = []
        while number > 0 :

            binary.append(1) if not number % 2 == 0 else binary.append(0)
            number //= 2

        binary.reverse()
        return "".join(str(binary))

    @staticmethod
    def octal(number: int):
        octal = []
        while number > 0:
            octal.append(number % 8)
            number //= 8

        octal.reverse()
        return "".join(str(octal))

    @staticmethod
    def hexadecimal(number: int):
        hexadecimal = []
        while number > 0:

            reference = {
                0: "0",
                1: "1",
                2: "2",
                3:"3",
                4: "4",
                5: "5",
                6: "6",
                7: "7",
                8: "8",
                9: "9",
                10: "A",
                11: "B",
                12: "C",
                13: "D",
                14: "E",
                15:"F",
            }

            hexadecimal.append(reference.get(number%16, ""))
            number //= 16

        hexadecimal.reverse()
        return "".join(str(hexadecimal))