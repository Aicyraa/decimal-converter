from utils.convert_method import Converters as cv


def main():

        print('''
               -- Select a convert method --
             -- binary, octal, hexadecimal -- 
        -- format should be "ConvertMethod Decimal" --'
        ''')


        while True:
            decimal = input('>> ').split()

            if len(decimal) > 2:
                _,__, *invalid = decimal
                print(f'Invalid ==> {", ".join(invalid)}')
                continue

            if decimal[0] == 'binary':
                print(f'Result ==> {cv.binary(int(decimal[1]))}' )
            elif decimal[0] == 'octal':
                print(f'Result ==> {cv.octal(int(decimal[1]))}' )
            elif decimal[0] == 'hexadecimal':
                print(f'Result ==> {cv.hexadecimal(int(decimal[1]))}' )
            else:
                print('Invalid Method')


if __name__ == "__main__":
    main()
