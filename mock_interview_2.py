"""Part A2: Bill of Materials (≈ 45 min)
A factory describes each product it makes as a list of components:
Table: 4 Leg, 1 Top, 12 Screw
Chair: 4 Leg, 1 Seat, 8 Screw
Leg: 1 Wood, 2 Screw
Top: 3 Wood, 1 Varnish
Seat: 2 Wood, 1 Fabric
A component can itself be made of components. Anything without its own line is a raw
material, which is bought, not made.
Write explode(boms, product, qty). It returns the total quantity of each raw material
needed to make qty units of product.
Call	Result
explode(boms, "Leg", 1)	{Screw: 2, Wood: 1}
explode(boms, "Table", 2)	{Screw: 40, Varnish: 2, Wood: 14}
explode(boms, "Chair", 1)	{Fabric: 1, Screw: 16, Wood: 6}
You can choose how to parse the text and how to represent boms.
"""


class Solution:
    products_catalogue = {}

    def __init__(self):
        with open("input.txt") as f:
            for line in f:
                entry = line.split(":")
                materials = entry[1].split(",")

                materials_entry = []
                for m in materials:
                    ents = m.strip().split(" ")
                    materials_entry.append([int(ents[0]), ents[1]])

                self.products_catalogue[entry[0]] = materials_entry

    def explode(self, boms: dict, product: str, qty: int):
        constr_mats: list[list[int, str]] = self.products_catalogue[product]
        for i in range(len(constr_mats)):
            constr_mats[i][0] *= qty
            # print(constr_mats[i])

        for i in range(len(constr_mats)):
            curr_material = constr_mats[i][1]
            quantity = constr_mats[i][0]

            if curr_material not in self.products_catalogue:
                if curr_material not in boms:
                    boms[curr_material] = quantity
                else:
                    boms[curr_material] += quantity
            else:
                self.explode(boms, constr_mats[i][1], quantity)

        return boms


solver = Solution()
result = solver.explode({}, "Chair", 1)
print(result)
