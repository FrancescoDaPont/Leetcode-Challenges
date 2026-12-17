test_input = """IN    WH/Stock/Shelf1  desk   10
IN    WH/Stock/Shelf2  chair  25
MOVE  WH/Stock/Shelf1  WH/Output  desk  4
OUT   WH/Output  desk  3
MOVE  WH/Stock/Shelf2  WH/Stock/Shelf1  chair  30
OUT   WH/Output  desk  2
IN    WH/Stock/Shelf1  chair  5
IN    WH/StockOld  desk  7
"""

actual_input = """IN WH/Stock/Shelf1  desk   13
MOVE   WH/Stock/Shelf1  WH/Stock/Shelf3/BinA  desk  6
IN  WH/Input monitor  29
MOVE  WH/Stock/Shelf3/BinA   WH/Output   desk   2
OUT WH/Stock/Shelf1   desk  7
IN WH/Output  chair   18
IN WH/Input  chair 5
MOVE  WH/Input WH/Output  monitor  15
MOVE   WH/Output WH/Scrap chair   11
MOVE   WH/Input  WH/Stock   chair 5
MOVE WH/Output  WH/Scrap desk   1
MOVE  WH/Output  WH/Stock/Shelf3/BinB desk  1
OUT  WH/Stock/Shelf3   keyboard 2
IN WH/Stock/Shelf2   desk 6
MOVE  WH/Stock   WH/Output chair   3
MOVE   WH/Stock  WH/Scrap  chair  2
MOVE  WH/Output WH/Stock/Shelf3   chair 7
IN   WH/Stock/Shelf2  keyboard 24
OUT   WH/Input monitor   14
IN  WH/Stock/Shelf3/BinA   keyboard   25
MOVE  WH/Stock   WH/StockOld   monitor  8
IN WH/StockOld  lamp   27
IN   WH/Stock/Shelf3/BinA   desk 25
OUT   WH/Scrap  desk   1
MOVE  WH/Output   WH/Stock/Shelf3/BinB monitor   2
IN WH/Stock/Shelf3/BinB chair   26
MOVE  WH/Stock/Shelf3/BinB  WH/Stock/Shelf2  monitor 1
MOVE  WH/Stock/Shelf3   WH/Stock/Shelf2   chair   1
MOVE  WH/Stock/Shelf3/BinB   WH/Stock/Shelf1 desk  1
MOVE WH/Output   WH/Scrap chair  3
MOVE  WH/Stock/Shelf3/BinB  WH/StockOld  monitor 1
MOVE WH/Stock/Shelf2  WH/Input   desk   1
MOVE WH/Scrap   WH/Stock/Shelf3/BinA   chair  9
OUT   WH/Stock/Shelf2  keyboard 10
MOVE  WH/Stock/Shelf1   WH/Stock/Shelf3/BinA   desk  1
MOVE WH/Stock/Shelf2   WH/Input   monitor  1
IN WH/Stock  lamp  7
MOVE WH/Stock   WH/Output   lamp  6
OUT  WH/Stock/Shelf3/BinA chair 7
MOVE   WH/Stock/Shelf3/BinA WH/Stock  desk   22
IN  WH/Stock/Shelf3  cable 15
IN WH/Input  cable 5
OUT   WH/Stock lamp   1
MOVE WH/Output  WH/StockOld keyboard   7
IN WH/Stock/Shelf3/BinA chair   21
MOVE   WH/Stock/Shelf2  WH/Stock/Shelf1   chair  1
MOVE WH/Input  WH/Stock/Shelf1  monitor   1
IN WH/Stock   chair   6
MOVE WH/Stock/Shelf3  WH/Input  cable 12
MOVE WH/Output   WH/Stock/Shelf2 monitor  12
OUT WH/Output  monitor  1
IN  WH/Stock  cable   24
MOVE WH/Stock WH/Output chair 13
MOVE WH/Stock/Shelf3/BinA   WH/Stock/Shelf3/BinB   desk   3
MOVE   WH/Input WH/Output   cable 6
MOVE WH/Stock   WH/Stock/Shelf3/BinA  chair   1
OUT   WH/Stock/Shelf2 desk 1
IN WH/Output   lamp  29
MOVE   WH/Stock/Shelf3/BinB WH/Stock/Shelf2 chair   9
OUT  WH/Scrap chair   3
MOVE  WH/Output WH/Stock   cable 1
MOVE WH/Stock/Shelf3/BinB   WH/Stock/Shelf2 desk   1
OUT  WH/Stock/Shelf3/BinB chair  16
OUT  WH/Stock/Shelf3   monitor   5
MOVE WH/Stock/Shelf2   WH/Stock/Shelf1  desk 4
MOVE WH/Stock/Shelf1   WH/Stock  desk 3
IN WH/Stock/Shelf3/BinB  monitor   20
MOVE   WH/StockOld   WH/Output  lamp 26
MOVE WH/Stock/Shelf2 WH/Stock/Shelf3/BinB desk   1
MOVE   WH/Stock  WH/Stock/Shelf3/BinA cable  5
MOVE WH/Stock/Shelf2  WH/Output monitor   3
OUT WH/Stock chair 3
IN   WH/Scrap lamp  22
MOVE  WH/Output  WH/Stock/Shelf3/BinB lamp  3
MOVE   WH/Stock   WH/Scrap chair 1
IN   WH/Input   monitor 30
MOVE  WH/Stock WH/Output  cable  6
MOVE WH/Output   WH/Scrap   lamp 57
IN   WH/Input  chair 7
IN WH/Input  lamp   15
OUT  WH/Input  lamp 15
IN   WH/Stock/Shelf1   chair 28
IN WH/Stock/Shelf3/BinB chair   11
MOVE   WH/Stock  WH/Stock/Shelf3/BinB monitor   1
MOVE  WH/Stock WH/Stock/Shelf3   desk   2
OUT   WH/Stock   cable  8
IN  WH/Stock/Shelf3   desk   28
IN   WH/StockOld  keyboard   30
OUT  WH/Stock/Shelf3/BinB desk 1
IN  WH/Output   cable   12
OUT   WH/Stock  cable  6
MOVE   WH/Stock   WH/Stock/Shelf3  desk  22
IN WH/Scrap  cable  5
MOVE WH/Stock/Shelf2 WH/StockOld  keyboard  6
OUT WH/Stock/Shelf3/BinA  chair 11
MOVE   WH/Stock/Shelf2   WH/Stock chair  2
OUT WH/Input  desk 1
IN  WH/StockOld   lamp   20
IN WH/Input monitor 21
IN   WH/Stock/Shelf1  monitor   23
MOVE   WH/Stock/Shelf3/BinA  WH/StockOld chair  12
MOVE  WH/Input  WH/Stock/Shelf1  cable   8
MOVE  WH/Input  WH/Stock/Shelf3/BinA   chair 6
IN  WH/Input  cable   17
OUT  WH/StockOld  keyboard 3
IN   WH/Stock/Shelf2   chair   11
IN   WH/StockOld   chair  28
MOVE  WH/Stock/Shelf3/BinA   WH/StockOld desk   4
MOVE  WH/Stock/Shelf1 WH/Stock/Shelf2   monitor  23
OUT WH/Stock/Shelf1 chair   29
MOVE  WH/Stock WH/Output   desk  1
OUT WH/Output  cable  23
OUT  WH/Stock/Shelf3 cable   2
IN  WH/StockOld  lamp 17
IN   WH/Output cable  18
IN   WH/Stock/Shelf2   cable   20
MOVE  WH/Scrap   WH/Output  lamp   47
IN   WH/Output   desk   6
MOVE WH/Output   WH/Stock cable   9
MOVE   WH/Stock WH/Output   chair   2
MOVE  WH/Output  WH/Scrap  cable  7
MOVE   WH/Stock/Shelf2   WH/StockOld  keyboard   3
OUT   WH/StockOld lamp  22
IN WH/Input   cable  26
MOVE WH/Stock/Shelf2   WH/Output chair   5
IN   WH/Stock/Shelf3  desk  28
IN   WH/StockOld cable   13
MOVE WH/StockOld  WH/Stock/Shelf1   lamp   8
OUT   WH/Stock/Shelf1   monitor 1
IN  WH/Stock/Shelf3/BinA   chair 5
MOVE   WH/Stock/Shelf3 WH/StockOld desk   76
OUT   WH/Stock/Shelf3/BinB  monitor  10
MOVE  WH/StockOld   WH/Stock   cable   13
IN   WH/Input  desk  30
MOVE WH/Stock/Shelf3/BinA  WH/Input  keyboard   27
OUT  WH/Output   desk  7
MOVE  WH/Scrap  WH/Output   cable   10
MOVE WH/StockOld  WH/Stock/Shelf3 lamp 2
MOVE   WH/Stock/Shelf3 WH/Scrap  desk 2
MOVE   WH/StockOld   WH/Scrap   monitor 1
IN   WH/Stock   monitor   5
MOVE   WH/Stock/Shelf3  WH/Input  cable  1
IN  WH/Input keyboard   16
MOVE  WH/Scrap  WH/Stock/Shelf2 chair  2
MOVE   WH/Scrap  WH/Stock/Shelf3/BinB   desk  1
IN WH/Stock/Shelf2   keyboard  5
OUT WH/StockOld  keyboard 43
IN   WH/Input   chair  28
IN WH/Input monitor   29
MOVE   WH/Stock/Shelf3/BinA  WH/Input  chair   6
OUT  WH/Stock monitor 3
MOVE   WH/Stock/Shelf3/BinA   WH/Stock/Shelf3/BinB   keyboard   15
MOVE WH/Input  WH/Stock/Shelf3/BinA   chair   4
OUT   WH/Input keyboard 24
OUT WH/Input chair 23
MOVE   WH/StockOld   WH/Scrap lamp 6
IN  WH/Stock desk  6
IN   WH/Stock/Shelf1   keyboard   6
OUT WH/Stock/Shelf3/BinB  desk 2
MOVE WH/Stock/Shelf1   WH/StockOld   chair  3
IN WH/StockOld   desk   7
OUT   WH/Stock/Shelf3/BinB   keyboard 10
MOVE  WH/Stock/Shelf3/BinB   WH/Stock/Shelf3/BinA keyboard   3
MOVE WH/Stock/Shelf1   WH/Stock   cable   8
IN WH/Input   desk   24
MOVE  WH/Stock/Shelf3/BinB  WH/Output  chair  2
MOVE WH/Stock/Shelf3/BinB WH/Stock keyboard 2
IN  WH/Stock  cable   17
MOVE   WH/Output   WH/Scrap monitor   1
MOVE   WH/Stock/Shelf3/BinB  WH/Output  lamp  1
MOVE  WH/Stock/Shelf3/BinA  WH/Output chair 6
MOVE WH/Input WH/Stock/Shelf1  cable   53
IN  WH/Stock/Shelf1 cable 16
OUT WH/Stock/Shelf2 cable  6
MOVE WH/Input WH/Stock/Shelf3/BinA   chair 2
MOVE   WH/Scrap WH/Output   lamp 34
IN  WH/Input   keyboard 13
OUT   WH/Stock/Shelf3   desk  1
MOVE   WH/Stock/Shelf2 WH/Output   monitor  2
MOVE WH/Scrap   WH/Input monitor   1
MOVE WH/Input  WH/Output chair 5
MOVE WH/Stock/Shelf1 WH/Stock/Shelf3/BinB  cable  9
MOVE WH/Stock/Shelf2  WH/Scrap  keyboard  8
OUT WH/Stock/Shelf3/BinB  monitor   2
MOVE WH/Stock/Shelf3/BinA   WH/Output   keyboard   2
MOVE WH/Input WH/Stock/Shelf3/BinA  monitor  19
MOVE  WH/Stock/Shelf3/BinB WH/Output  monitor 1
OUT WH/StockOld  desk   23
IN   WH/Stock/Shelf3/BinB chair 21
OUT WH/Stock   cable 2
OUT   WH/Output  keyboard  1
OUT  WH/Stock/Shelf3/BinB cable  7
IN WH/Output  monitor   8
MOVE WH/Stock WH/Stock/Shelf3/BinB  chair  1
IN  WH/Stock  desk  13
IN WH/Stock/Shelf3/BinA   cable 6
MOVE WH/Stock/Shelf1  WH/Output   keyboard 4
IN WH/Input cable 15
MOVE  WH/StockOld   WH/Output  keyboard 9
IN   WH/Stock/Shelf3/BinB  desk  8
IN   WH/Input keyboard   25
MOVE  WH/Stock/Shelf2   WH/Stock   cable 11
MOVE   WH/Stock   WH/Stock/Shelf3 desk   2
IN  WH/Output keyboard 7
MOVE WH/Stock/Shelf3 WH/Input  lamp 8
MOVE  WH/Scrap  WH/Output   cable   1
MOVE WH/Scrap  WH/Stock/Shelf3/BinA  chair  7
IN WH/Stock/Shelf3/BinA  desk  18
MOVE WH/Stock WH/Output cable   50
MOVE  WH/Scrap WH/Output   cable 1
MOVE   WH/Stock/Shelf3/BinB  WH/Output desk 9
IN  WH/Input  desk  23
OUT  WH/Stock/Shelf3   chair  6
IN  WH/Input desk  5
MOVE   WH/Scrap  WH/Output  desk   1
MOVE  WH/Scrap   WH/Stock   chair   2
MOVE WH/Stock/Shelf1   WH/Stock/Shelf3/BinA  lamp   4
MOVE  WH/Stock/Shelf3/BinA   WH/Stock/Shelf3  keyboard   15
OUT   WH/Output  desk 10
MOVE  WH/Stock/Shelf1   WH/Stock/Shelf3/BinB   desk   1
OUT  WH/Output keyboard 8
MOVE   WH/Stock/Shelf2   WH/Stock/Shelf3  keyboard  1
MOVE WH/Stock/Shelf3  WH/Output keyboard 1
MOVE   WH/Scrap  WH/Stock/Shelf3/BinA  monitor   3
MOVE  WH/StockOld   WH/Output keyboard   11
MOVE  WH/Stock/Shelf3/BinA   WH/Output   cable 2
MOVE   WH/Stock/Shelf3/BinB  WH/Stock/Shelf1 chair 24
MOVE WH/Stock/Shelf1   WH/Stock   keyboard  1
MOVE WH/Output WH/Scrap   monitor 13
IN   WH/Stock/Shelf1 chair 13
IN WH/Input  desk  11
IN  WH/Stock/Shelf3/BinB   lamp  14
OUT WH/Stock  chair 2
IN WH/Input   keyboard  13
MOVE WH/Stock/Shelf2 WH/StockOld   chair  10
MOVE  WH/Stock/Shelf3/BinA WH/Output chair   3
IN WH/Output   monitor 30
OUT WH/StockOld keyboard   5
IN  WH/Output   chair  29
MOVE   WH/Input WH/Stock chair   1
MOVE WH/Stock/Shelf1 WH/Stock  cable   5
OUT  WH/Output  monitor   8
MOVE   WH/Stock/Shelf3/BinA  WH/StockOld monitor   25
MOVE WH/Stock/Shelf1 WH/Stock   chair 33
MOVE   WH/Stock/Shelf2  WH/Output   keyboard  1
MOVE  WH/Scrap WH/Stock/Shelf3  chair   1
MOVE   WH/Stock/Shelf2  WH/Stock/Shelf3/BinA   cable  3
MOVE WH/Stock  WH/Output cable   10
OUT WH/Stock  keyboard   1
MOVE   WH/Stock WH/Stock/Shelf3/BinA chair  22
MOVE   WH/Output WH/Stock/Shelf1   monitor 2
MOVE WH/Input WH/Output  keyboard  53
MOVE WH/Output WH/Stock/Shelf3/BinB  lamp   59
OUT WH/Scrap lamp   4
MOVE   WH/Stock/Shelf3 WH/Stock   desk 3
OUT WH/Input keyboard  6
MOVE  WH/Stock/Shelf3/BinB  WH/Input monitor   7
MOVE WH/Input WH/Stock/Shelf3 desk   85
MOVE WH/Input  WH/Output cable  39
OUT  WH/Stock/Shelf3/BinB   lamp  39
MOVE  WH/Output   WH/Input   lamp 1
MOVE  WH/Output  WH/Scrap   monitor   6
MOVE   WH/Stock/Shelf1   WH/Stock  monitor   1
OUT WH/Stock/Shelf2   chair   3
MOVE  WH/Output   WH/Stock/Shelf3/BinA monitor   20
MOVE WH/Stock/Shelf3 WH/Stock/Shelf2 chair  1
IN WH/Input monitor  28
MOVE   WH/Stock/Shelf3   WH/Stock/Shelf1   lamp  2
MOVE WH/Stock   WH/Input   cable   1
IN   WH/Output monitor 5
IN WH/Stock/Shelf3/BinB   keyboard   27
IN WH/Input  desk 27
IN   WH/Stock/Shelf3  cable 30
IN   WH/Input  chair 16
MOVE  WH/StockOld  WH/Stock/Shelf2   keyboard   4
OUT   WH/Scrap monitor   1
OUT WH/Output   chair   55
OUT WH/Stock keyboard 2
MOVE   WH/Stock/Shelf3 WH/Output cable 38
MOVE   WH/StockOld  WH/Input   keyboard  2
IN  WH/Stock cable 25
MOVE  WH/Stock/Shelf3/BinB WH/StockOld   chair 4
IN   WH/Input   chair 23
MOVE   WH/Input WH/Stock/Shelf3  desk 18
MOVE  WH/Output WH/Input  monitor  18
IN  WH/Stock   cable 15
OUT   WH/Input  lamp  1
MOVE WH/StockOld   WH/Output  chair 6
MOVE  WH/StockOld  WH/Input  desk  57
MOVE WH/Scrap WH/Stock/Shelf3/BinB monitor  5
MOVE  WH/StockOld  WH/Scrap  desk   13
MOVE   WH/Stock WH/Input monitor   2
MOVE  WH/Stock/Shelf3/BinA WH/Input   cable   7
MOVE  WH/Stock  WH/Output   monitor   1
MOVE WH/Stock/Shelf3/BinB  WH/Output chair 4
OUT  WH/Input  monitor  79
MOVE   WH/Input  WH/Stock/Shelf3/BinB   monitor  23
IN   WH/Stock/Shelf2   monitor  24
IN   WH/StockOld   desk 16
MOVE  WH/Scrap WH/Output monitor 3
IN WH/Input chair 14
MOVE   WH/Stock/Shelf3/BinB WH/StockOld desk  1
OUT  WH/Input keyboard   7
OUT WH/Stock/Shelf3/BinB monitor 10
IN   WH/Input   desk   15
IN WH/Output chair   8
MOVE  WH/Stock/Shelf3  WH/Stock/Shelf3/BinA  lamp  2
MOVE WH/Input WH/Scrap monitor 11
MOVE   WH/Input   WH/Stock/Shelf3/BinB chair  29
MOVE   WH/Stock   WH/Output  monitor   8
MOVE  WH/Stock WH/Output   cable  49
IN   WH/Input   cable 30
OUT  WH/Input   desk   73
MOVE  WH/Scrap WH/Stock/Shelf2  cable 3
MOVE  WH/Stock/Shelf3/BinA  WH/Scrap   desk   19
IN   WH/Stock/Shelf3/BinA  chair  23
OUT  WH/Input desk   19
MOVE WH/Input WH/Scrap   keyboard 2
IN  WH/Stock/Shelf2  desk   24
MOVE WH/StockOld WH/Stock/Shelf2  chair   42
"""


class Solution:
    def stock_ledger(self, text: str):
        stock = {}
        rejected = []

        if text == "":
            return stock, rejected

        format_text = text.splitlines()
        print(format_text)

        def add_stock(origin: str, product: str, qty: int):
            prod_dict = {product: qty}
            if origin not in stock:
                stock[origin] = prod_dict
            else:
                if product in stock[origin]:
                    stock[origin][product] += qty
                else:
                    stock[origin][product] = qty

        def remove_stock(origin: str, product: str, qty: int):
            if origin not in stock:
                return False

            if product not in stock[origin]:
                return False

            if stock[origin][product] < qty:
                return False
            else:
                stock[origin][product] -= qty
                return True

        curr_line = 1
        for line in format_text:
            # Case IN
            if line[0] == "I":
                keywords = line.split()
                origin: str = keywords[1]
                product: str = keywords[2]
                qty = int(keywords[3])
                add_stock(origin, product, qty)
            # Case OUT
            if line[0] == "O":
                keywords = line.split()
                origin: str = keywords[1]
                product: str = keywords[2]
                qty = int(keywords[3])

                success = remove_stock(origin, product, qty)
                if not success:
                    rejected.append(curr_line)

            # Case MOVE
            if line[0] == "M":
                keywords = line.split()
                origin: str = keywords[1]
                destination: str = keywords[2]
                product: str = keywords[3]
                qty = int(keywords[4])

                success = remove_stock(origin, product, qty)
                if not success:
                    rejected.append(curr_line)
                else:
                    add_stock(destination, product, qty)

            curr_line += 1

        # total_stock = 0
        # if "WH/Output" in stock:
        #     for prod, qty in stock["WH/Output"].items():
        #         total_stock += qty

        return stock

    # Part Ciù (2)
    def location_total(self, text: str, location: str):
        stock = self.stock_ledger(actual_input)
        print(stock)
        products_catalogue = {}
        if location == "" or text == "":
            return products_catalogue

        locations = []
        for loc in stock:
            if location in loc:
                new_loc = loc.replace(location, "")
                if new_loc == "" or new_loc[0] == "/":
                    locations.append(loc)
                print(location, " in ", loc, "; new_loc: ", new_loc)

        for wh_loc in locations:
            if wh_loc in stock:
                for product, qty in stock[wh_loc].items():
                    if product not in products_catalogue:
                        products_catalogue[product] = qty
                    else:
                        products_catalogue[product] += qty
        total_stock = 0
        for prod, qty in products_catalogue.items():
            total_stock += qty
        return products_catalogue, total_stock


solver = Solution()
result = solver.location_total(actual_input, "WH/Stock")

print("RESULT: \n", result)
